# 收缩热窗在截断高度以上的误差

**研究推导，待复核。** 使用[内盒条件高斯比较](cavity.md#尺度)的 $a=a_H,l=\ell_H,r,R=r/a,s=5^{N-H}$ 和其正概率 $\mathbb Q$。以下在每个 $N$ 充分大的容许环面上计算，使用同一正增广律的真实活动变量及辅助噪声。写 $X^\circ=X-\mathbb E_{\mathbb Q}X$，本页只在这个记号中用改动后的均值。

## 结论

固定一枚实光滑紧支窗 $f$，置 $f^{(r)}(x)=f(x/r)$。$Z$ 在高度 $H$ 取[小的共同规范](cavity.md#一份固定外部下的密度)，在固定物理邻域外延零，所得表仍记为 $\bar Z$。$W$ 为[实系数插值](green.md#粗协方差和插值)，作用于复标量。令
$$
       U_{H,s}(f)= R^{-2}s^{-3}
               \sum_{x\text{ 在细格}} f\big(x/(sR)\big)
                                      |(W\bar Z)(x)|^2 .
$$
则任意固定 $1\le p<\infty$ 有
$$
   \boxed{\quad
        \left\|(e r^2)^{-1} T_N(f^{(r)})^\circ
                    -U_{H,s}(f)^\circ\right\|_p
           \le C_{f,p}l^C\big(R^{-1/2}+R a^{1/2}+a^{1/4}\big).
     \quad}                                                        \tag{1}
$$
右端趋零。这里 $T_N$ 用[原格真实模长](thermal.md#结论)，所以无论有限体积或逐层的加法中心如何选择，取中心化后一样。以下证明还说明，在任意给定固定支撑内，读固定光滑热窗可用高度 $H$ 的局部读数替换，任意次的矩范数误差趋零。若需比原点周围 $4d$ 更大的支撑，在[选正活动积分](cavity.md#一份固定外部下的密度)时一次增大固定物理盒即可。

## 沿真实活动积分分解

对 $j\ge H$ 记 $a_j=d5^{-j},\ g_j=e\sqrt{a_j},\ l_j=-\log g_j$。在[不重排的插入](../diagonal/insertion.md#定义与场界)和[局部折叠读数](../diagonal/localize.md#定义)中用测试 $f_j(q)=f(a_j q/r)$。记
$$
    S_j=\sum_q C_j^\flat(q;f^{(r)}),\qquad
    R_j(q)=\sum_{x\in B(q)} C_{j+1}^\flat(x;f^{(r)})
                               -P_j^\flat(q;f^{(r)}).
$$
$B(q)$ 为 $125$ 个子站。$S_N$ 在当前活动积分中等于 $e\epsilon^2\sum_x f(\epsilon x/r)\rho_x^2$，因为[最细模长无截断](interior.md#从细格读到高度-h)。各高度只有 $O_f((r/a_j)^3)$ 个可能非零的 $q$，测试值一致有界。$H$ 足够大后这些站及其步比较所需全部邻域在正活动积分内部，余地由 $\sum_{j\ge H}a_j(1+l_j)=o(1)$ 给出。给定保留数据、终点和已生成至 $j$ 的配置，下一步仍按原活动积分，因 $\mathbb Q$ 的额外因子不读更细活动标签。

对每个 $j$，除去 $\mathbb Q$ 概率小于 $a_j$ 任意幂的事件，在固定扩大物理盒内有
$$
               |z_j|\le C l_j^2,\qquad
       \text{存在实规范使 }\ \|A_j\|_\infty\le Cg_j l_j^2 .
\tag{2}
$$
这是对每个 $j$ 用[守卫](../diagonal/guard.md#闭盒中的读数)及[实势估计](../diagonal/reconstruct.md#局部小规范)，然后用 $\mathbb Q$ 对原律的有界密度。可只要求这个高度自身的条件，事件由至 $j$ 的配置决定。不同高度无需选嵌套的规范。若 (2) 失败，各局部插入有截断后 $C_f a_j$ 的确定界，由[插入界](../diagonal/insertion.md#定义与场界)和[条件均值定义](../diagonal/kernel.md#统一凸性与局部协方差)即可。因此在下述每步的 $L^p$ 估计中，这些失败事件的代价小于 $a_j$ 任意幂，可逐层求和。

## 一个高度上的中心涨落

在 (2) 成立的给定配置上，对每个 $q$ 用[条件核的球内比较](../diagonal/localize.md#一个球内的条件密度)，以及[外部标签影响的指数尾](../diagonal/kernel.md#统一凸性与局部协方差)。令 $\mathcal B_q$ 为该处的步标签球。给定球外全部标签有
$$
     \big|\mathbb E_{\rm step}(R_j(q)\mid
                    \eta_{\mathcal B_q^c})\big|
                              \le C e^{-cK l_j}.
\tag{3}
$$
与[原条件涨落界](../diagonal/localize.md#条件涨落与逐色求和)相比，利用 (2) 可在本处将振幅上界改为
$$
          \operatorname{osc}_{\mathcal B_q} R_j(q)
                             \le C a_j^2 l_j^C .
\tag{4}
$$
具体取与 (2) 同一张表、球外固定物理距离处延零的参考解，给出归一数据 $O(g_j l_j^2)$。在下一层加任意窗内标签后，参考数据至多 $C g_{j+1} l_{j+1}^C$。按[球心规范匹配](../diagonal/localize.md#球心的读数)，实际读数与该参考读数相差至多 $C e^{-cK l_j}$。参考读数自身由[零点无一次项的界 (3)](../diagonal/insertion.md#定义与场界)至多 $C a_j g_j^2 l_j^C$。$P_j^\flat$ 在给定配置下为常数。这证明 (4)。使用 (2) 时参考解的输入可以选这张更小的表，因为满足同一临界解和曲率条件，并不改变活动积分或相对中心。

依 $O(l_j^3)$ 色将同色的标签球隔开。每个 $R_j(q)$ 只读球内标签，故对同色总和的实参数指数可逐球用 (3)–(4) 作条件 Hoeffding 估计，不需要条件独立。再按色用 Hölder。两种符号的对数矩母函数均至多
$$
 C(r/a_j)^3\big(|v|e^{-cK l_j}+v^2 a_j^4 l_j^C\big)
                      \qquad(v\in\mathbb R).
$$
积分尾界，加入 (2) 的例外代价，得
$$
       \left\|\sum_q R_j(q)\right\|_p
                 \le C_{f,p}r^{3/2}a_j^{1/2} l_j^C
                        +C_{f,p}r^3 a_j .
\tag{5}
$$
依[步比较的选参次序](../diagonal/localize.md#定义)取 $K$ 足够大，使所有此类 $e^{-cK l_j}\le C a_j^5$。失败事件的估计可按每一固定 $p$ 调整用到的任意幂，不需再增大 $K$。

## 条件均值的抵消

记 $d_j(q)=P_j(q,0;f^{(r)})$，它与粗配置无关。则
$$
  \left\|\sum_q
       \big(P_j^\flat(q;f^{(r)})-d_j(q)-C_j^\flat(q;f^{(r)})\big)
      \right\|_p
                  \le C_{f,p} r^2 a_j^{1/3}.
\tag{6}
$$
在 (2) 上，像[同一张表上的计算](../diagonal/reconstruct.md#在同一张表上抵消)那样把实际局部读数换成整张小表 $U$ 上的读数，每项只付 $C e^{-cK l_j}$，$\|U\|_\infty\le C g_j l_j^2$。用[齐次抵消 (5)](../diagonal/kernel.md#齐次抵消与平滑测试)，
$$
  D_j(q,U;f)=P_j(q,U;f)-P_j(q,0;f)-C_j(q,U;f),\qquad
                         \sum_q D_j(q,U;1)=0 .
$$
$D_j$ 右边另等于单步修正 $L_j(q,U;f)-L_j(q,0;f)-f_j(q)\sigma_j(q,U)$，其中的 $f$ 取各层实际表。先把 $q$ 下方测试全部改成 $f_j(q)$，系数误差 $O_f(a_j/r)$。沿 $0$ 至 $U$ 用[单步修正的导数 (4)](../diagonal/kernel.md#单步修正)，这一步误差至多
$$
               C (r/a_j)^3(a_j/r)a_j^2 l_j^C\|U\|_\infty
                   \le C r^2 a_j^{1/2} l_j^C .
$$
对余下的 $\sum_q f_j(q)D_j(q,U;1)$，沿同一直线积分，每个数据导数 $\partial_{U_z}$ 前的系数可改成 $f_j(q)-f_j(z)$。由[步密度导数 (4)](../diagonal/insertion.md#单步密度的平方小量)与单步修正，只须估计
$$
   C a_j^{2-1/12}\|U\|_\infty
      \sum_{q,z}|f_j(q)-f_j(z)|e^{-c d(q,z)}
         \le C r^2 a_j^{1/2-1/12}l_j^C .
$$
这里至少一个站在支撑内。对数幂可吸收，连同例外事件得 (6)。

由 (5)–(6)，扣除常数后逐高度相加，得到
$$
        \|(S_N-S_H)^\circ\|_p
              \le C_{f,p}\big(r^{3/2}a^{1/2}l^C+r^2 a^{1/3}\big).
\tag{7}
$$
同一证明也给固定测试的结论，令 $r=1$，保持由原 $r$ 选择的 $H$ 即可。

## 高度 H 的二次项

在高度 $H$，小规范和标量截断上界是 $\mathbb Q$ 上的确定界。按[插入定义 (1)](../diagonal/insertion.md#定义与场界)及其导数估计，取同一表 $U=(g_H\bar Z,\bar A)$，上确界至多 $C g_H l^3$。去掉各高度的 $\sigma_j$ 项，每个站损失至多
$$
             C a g_H l^C\|U\|_\infty^2\le C a^{5/2}l^C .
$$
确实每一级按该页的 $5^{-2(j-H)}$ 因子和 $125^{j-H}$ 个后代求和，剩下 $a\sum_{j\ge H} g_{j+1}l_{j+1}^8$ 乘数据平方。最细临界标量 $\psi_F$ 用最细归一，$s\psi_F$ 在固定数据小球有统一全纯界。其零点一阶仅为标量槽，按[经典二次式](cavity.md#局部活动积分的比较)，细实分量的响应是 $W\bar Z/\sqrt s$，用 $g_N=g_H/\sqrt s$ 换成 $\psi_F$。故
$$
            s\psi_F(x)=g_H(W\bar Z)(x)
                           +O(g_H^2 l^C+a^2 g_H l^C).
$$
这里用[去掉细负质量的核差界](green.md#粗协方差和插值)。有限环面与无限表的差在所读内部仅有指数尾。代入
$\epsilon e^{-1}\sum_x f(x/(sR))|\psi_F(x)|^2$，每个粗站的主系数为 $a g_H^2/e=e a^2$ 乘 $s^3$ 个后代的平均，误差仍为 $C a^{5/2}l^C$。只有 $O_f(R^3)$ 站，除以 $e r^2$ 至多付 $C R a^{1/2}l^C$。合并 (7) 得 (1)。
