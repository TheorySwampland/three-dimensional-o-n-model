# 任意稀疏率下由带噪空点定位红线

固定三维有序点 $s$ 和整数 $N\ge2$。按[独立删线](thinning.md)，每条无限线以概率 $0<r\le1$ 标红。从删去全部红线后的图取得[同一种空点记录](conditional.md)，仍记作 $O$，允许固定的独立噪声。记 $u_x$ 为全部红访问数，$d=d_s$，$\Pr_r^\circ$ 为按 $u_0/(rd)$ 乘权的概率，另可等概率选择原点的红访问及方向。下文为研究证明，待复核。

## 同一事件用于所有稀疏率

存在一列只读 $O$ 的事件 $D_L$，使得
$$
 \boxed{\begin{aligned}
        \lim_{L\to\infty}\inf_{0<r\le1}\Pr_r^\circ(D_L)&=1,\\
        \Pr_r(D_L)&\le C_L r,\\
        \Pr_r(D_L,\ u_x=0\ \forall x\in Q_j)&\le C_L r e^{-cj}.
 \end{aligned}}                                                       \tag{1}
$$
$Q_j$ 为中心在零、半径为 $j$ 的立方盒。$c>0$ 与 $L,j,r$ 无关。令 $p_r(O)=\mathbb E_r[u_0\mid O]$，则
$$
 \boxed{\qquad
    \lim_{\epsilon\downarrow0}\sup_{0<r\le1}\Pr_r^\circ(p_r\le\epsilon)=0,
               \qquad c' r\le\mathbb E_r p_r^2\le C r .
       \qquad}                                                        \tag{2}
$$
若给定 $O$ 另抽一份红访问表 $u'$，与第一份条件独立，仍只按第一份 $u_0$ 取根，则
$$
           \sup_{0<r\le1}\Pr_r^\circ\left(\sum_{x\in Q_j}u'_x=0\right)
                       \longrightarrow0\qquad(j\to\infty).            \tag{3}
$$
它把另抽的红线定位到原根附近，精度以格点为单位，哪怕 $r$ 远小于任何预先指定尺度的逆幂。

**证明。** 原样取[无根分解第一节](conditional.md#一可数个有限质量的记录集)的 $D_L=\bigcap_{l\ge L} E_l$。在 $\Pr_r^\circ$ 下，原图和指定的红根路径恰服从只删一路时的取根律，其它线仍以概率 $r$ 独立标红。给定原图，删去更多线只使
$$
      I_e(\xi)\,[Q(u_x,u_y)-Q(0,0)]
$$
增加或不变。这里用[条件信号 (2)](vacancy.md#一给定删去的路径)，$\xi$ 是无噪声的比特。给定被删路径和外部记录、在孤立边上重抽闭环时，所有标记概率及取根因子均不变。因此该页的分组独立估计仍成立，取根时对全体表的中心化误差概率仍为 $O(e^{-c l})$，常数与 $r$ 无关。信号下界则由仅删根路径给出，所以 (1) 第一行成立。

按最近一次红访问到原点的空间距离 $k$ 分组。对 $k\ge2L+C_*$，取 $l=\lfloor k/2\rfloor$，常数 $C_*$ 只需大于固定观察半径的两倍加六。这里 $E_l$ 在同一份噪声下与未删时的读数相同。给定原图和噪声，距离 $k$ 的层上至少有一条线被选的概率至多 $r\sum_{|x|_\infty=k} n_x(G)$。故这一组与 $D_L$ 的交概率至多 $C r(1+k)^2e^{-c_1 k}$，用未删测试的指数尾及 Cauchy 即可。较小的 $k$ 只用红访问均值 $rd$。没有红线时，未删测试通过全部长度的概率为零。求和得到 (1) 其余两行。

现在
$$
  \Pr_r^\circ(p_r\le\epsilon)
    \le\Pr_r^\circ(D_L^{\rm c})+\epsilon C_L/d .
$$
先取 $L$ 再取 $\epsilon$ 即得 (2) 首式。下界用 $\mathbb E_r p_r^2=rd\,\mathbb E_r^\circ p_r$。上界用条件 Jensen，且原图给定后 $\mathbb E[u_0^2\mid G]\le r n_0(G)^2$。

更一般地，令 $A$ 为第二份样本和 $O$ 上的任一事件，允许随 $r$ 变化。固定 $L,K$ 和任意 $j$，有
$$
 \begin{aligned}
  \Pr_r^\circ(A)
    &\le \Pr_r^\circ(D_L^{\rm c})+\Pr_r^\circ(u_0>K)
                        +\frac K{rd}\Pr_r(D_L,A)\\
    &\le \Pr_r^\circ(D_L^{\rm c})+\Pr_r^\circ(u_0>K)
             +\frac{K C_L}d e^{-cj}
             +K\sum_{x\in Q_j}\frac{\mathbb E_r[u'_x\mathbf1_A]}{rd} .
 \end{aligned}                                                       \tag{4}
$$
第二行对 $u'$ 使用 (1) 后，只在第二份盒内有红访问时求和。第二项至多是单条根路径取根时 $\Pr^\circ(n_0(G)>K)$。取 $A$ 为 (3) 的事件，最后一项为零，得到 (3)。对任意事件列，只要最后各固定点的取根概率趋零，依次选 $L,K,j$ 再沿该列取极限，左边也趋零。

## 整批红线的长波条件方差

对连续实紧支函数 $f$，用 $D$ 表示路径扩散常数，记
$$
          U_R=\sum_x f(x/R)u_x,\qquad
          V_R=\mathbb E_r[U_R\mid O].
$$
对 $R\to\infty$ 及任意 $0<r=r_R\le1$ 满足 $\sup_R rR<\infty$，有
$$
 \boxed{\begin{aligned}
   \frac{\mathbb E_r|U_R-V_R|^2}{rR^5}&\longrightarrow0,\\
   \frac{\operatorname{Var}_r V_R}{rR^5}&\longrightarrow
           2d\iint\frac{f(x)f(y)}{4\pi D |x-y|}\,dx\,dy .
 \end{aligned}}                                                       \tag{5}
$$
其中 $rR\to0$ 时，通常的 $R^{-2}U_R$ 趋于零，(5) 仍保留稀疏极限的整个二阶系数。和[单线的强度积分](profile.md)相比，这里在真正的平稳概率下估计，条件律可以看全格的记录。

先按原图用标记的独立性。令 $U_R(P;f)$ 为单条路径的贡献，$U_R^{\rm all}$ 为全部无限线的贡献，则
$$
 \mathbb E_r U_R^2=
   r(1-r)\mathbb E_{\Pi_s}\sum_P U_R(P;f)^2+
                          r^2\mathbb E_{\Pi_s}(U_R^{\rm all})^2 .      \tag{6}
$$
第一项用[单线的两点强度 (3)](profile.md#占用的二阶误差)。第二项由遍历性有 $R^{-3}U_R^{\rm all}\to d\int f$ 于 $L^2$，用单点二阶矩及阶梯近似即可。因此原读数的方差已有 (5) 第二行极限，只须证明第一行。

抽子列使 $rR\to\lambda$。在 $\lambda>0$ 时，[云的极限](cloud.md#结论)和[空点恢复](vacancy.md#一个固定局部统计量)均可使用。确实与 $\lambda/R$ 共同用均匀标记，改变的缩放访问总数在固定紧集上的期望为 $O(|rR-\lambda|)$，改变的空点局部读数之和除以 $R^2$ 也有这个界。由 (6)，$R^{-2}U_R$ 的二阶矩收敛到极限占用的二阶矩，后者由云的 Laplace 泛函在零处展开两次得到。先取 $f\ge0$，一般 $f$ 用正负部。于是平方一致可积。给定同一 $O$ 的两份独立样本分别与同一局部恢复读数之差依概率趋零，故相互之差于二阶均方趋零。这给出 (5) 首式。

以下令 $\lambda=0$，先取 $f\ge0$。在第一份样本以 $u_x$ 取根，允许 $x/R\to z$。除指定根线以外，所有其它红线在支撑盒内的访问数除以 $R^2$ 后，期望为 $O(rR)$，因为原图在任一格点的访问期望在根律下由 Cauchy 及单点二阶矩一致控制。同一噪声下，从只删根线改成删去所有红线，缩放恢复读数之差也有这一阶的绝对均值上界。故由[单线恢复](vacancy.md#三单条路径)，$R^{-2}U_R$ 在此律下仍与同一记录统计量之差依概率趋零，且前者依分布趋于从 $z$ 出发的双向布朗占用。

在第二份样本取根于 $x+y$，任意固定 $y$ 都有同样的恢复结论。用 (4) 平移到 $x$，将第二份的恢复误差事件转到第一份取根律。记 $U'_R$ 为第二份样本读数，这就给出在第一份 $x$ 取根律下 $R^{-2}U'_R$ 仍有刚才的分布极限。故
$$
 \frac{\mathbb E_r U_R U'_R}{rR^5}
      = d R^{-3}\sum_x f(x/R)
                    \frac{\mathbb E_r[u_x R^{-2} U'_R]}{rd}
$$
的下极限至少为 (5) 第二行右端，方法同[取根求和 (3)](profile.md#占用的二阶误差)，对非负测试用 Fatou。由 (6) 相应的未条件化二阶矩除以 $rR^5$ 已趋于同一极限。两者之差给出 (5) 第一行，再用正负部分及三角不等式即可。
