# 低于体积的场端总量不能改变内区二荷的量级

**原格推导，待复核。** 取[全格的补场比较](budget.md)的全部前提与记号。三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)，用全格自由穷竭，$J=R/s\ge1000$，$W_R\le C_0 a_s$，非负纵场 $h_i\le C_0 H_s$ 于 $Q_{10R}$，$H_s=(s^3 a_s)^{-1}$。对 $0\le d\le h$，记
$$
      \mathcal A=\sum_x d_xm_x(h),\qquad
      \mathcal B=\sum_x d_x[m_x(h)+a_s],\qquad
      \mathcal D=\left(\operatorname{Av}_{i\in Q_R}
            \frac{|U_i(h)-U_i(h-d)|^2}{b_s^2}\right)^{1/2}.
$$
则存在固定 $\eta>0$，使
$$
      \boxed{\qquad
       \mathcal D\lesssim (\mathcal B/J^3)^\eta,\qquad
       \mathcal D\lesssim_{C_1}(\mathcal A/J^3)^\eta
         \quad\text{若 }\operatorname{supp}d
              \text{ 可用至多 }C_1J^3\text{ 座边长 }s\text{ 的盒覆盖}.
       \qquad}                                                     \tag{1}
$$
特别允许 $O(R)$ 的支撑直径。这去掉了[先前界 (1)](budget.md#结论)的 $J^\epsilon$，代价是未取较优的 $\eta$。即使总量仅为 $o(J^3)$，也已排除二荷的正比例均方变动。核心是在[横向二次变分](../surplus/quadratic.md)中允许倾斜随第一枚端点和所选对偶权改变，以得到严格高于二次的局部平均，再与[内区行和 (10)](row.md#磁化门槛变化时)插值。

## 远处一枚时间标记的强一点的均方界

沿用[远处保留一枚普通端](budget.md#在远处比较中保留一枚实际普通端)的 $v+b$ 背景，$0\le v\le h$，$b=uH_s$，$0<u\le1$。令 $I,J'$ 为相距 $r\ge100s$ 的两座边长 $\asymp s$ 的盒，$I$ 已按该文的固定细分选取。取 $z$ 与 $I$ 相距 $\asymp s$，使 $K(i,z)\gtrsim g_s$ 于整个 $I$。写
$$
    \ell_{ij}=\frac{\langle S_i S_j\rangle_{v+b}}{b_s^2},
      \qquad p_j(i)=\frac{\langle S_jY_i\rangle_{v+b}}{a_s b_s},
      \qquad
      A_{ij}=\frac{\int T_i T_j\,d\mu_{z,v+b}}
                         {a_s b_s^2}.
$$
$S_i=\sin2\theta_i$，$\mu_{z,v+b}$ 是从 $z$ 到全部实际场端的实色路，$i\in I,\ j\in J'$。这些量非负且有常数上界，见[内区荷矩](local.md)与[真路指数矩](tilt.md#真路上的偶数枚切口)。选择
$$
               \frac3{3-D_2}<p<2,\qquad m=p/(p-1)>2 .
$$
本页所有 $L^p$ 范数都采用各自格盒的均匀概率。对每个固定 $0<\xi<1/20$ 有
$$
           \boxed{\qquad \|A_{\cdot j}\|_{L^m(I)}
                          \lesssim_\xi p_j(z)^{1-\xi} .\qquad}       \tag{2}
$$

与[远处时间矩 (2)](../surplus/distance.md#保留一次远处标记的全部矩)一样，对 $f\ge0$、$\|f\|_{L^p(I)}\le1$，任意固定正整数 $k$ 有
$$
       \int T_j \left(\operatorname{Av}_{i\in I} f_i T_i\right)^k
                    d\mu_{z,v+b}
                   \lesssim_k a_s b_s^{k+1}.                       \tag{3}
$$
只需说明最近邻图的求和。令 $D_2<\rho<3/m$。选定每枚标记的最近邻，平局取编号最小，所得图除树外只有二环。叶子的求和由 $b_d/b_s\lesssim (s/d)^\rho$ 及 Hölder，每次付 $C b_s$，其中 $d$ 是最近距离并下截到一、上截到 $s$。最后二环的求和用离散卷积。以 $s^{-3}$ 倍计数测度，在 $I$ 外令 $f$ 为零，核
$$
           \mathbf1_{\{|x|_\infty\le C s\}}
                 (s/(1\vee|x|_\infty))^{2\rho}
$$
有一致 $L^{m/2}$ 范数。由 $1+1/m=1/p+2/m$，Young 卷积后再与 $f$ 配对，二环付 $C b_s^2$。这对重合标记也成立。故原证明在所选 $p$ 上给 (3)。在 $T_j\,d\mu_{z,v+b}$ 下用 (3) 和总质量 $a_s b_s p_j(z)$ 插值，取 $1/k\le\xi$，得 (2)。

## 逐端使用不同的倾斜

固定 $i\in I$。取 $w\ge0$，$\|w\|_{L^p(J')}\le1$，置
$$
             c_j=\frac{w_j}{|J'|},\qquad
             \epsilon_j=\frac{\delta}{\Gamma_s}w_j^{2-p}
                             \quad (j\in J')
$$
并在 $J'$ 外取零。则
$$
           \sum_{j:\epsilon_j>0}c_j^2/\epsilon_j
                \lesssim_\delta b_s,\qquad
          \|\Gamma_s\epsilon\|_{L^{p/(2-p)}(J')}\le\delta .
$$
由于 $p/(2-p)>3/(3-2D_2)$，可在[非均匀剂量 (6)](tilt.md#非均匀剂量)取该指数。$\delta>0$ 只需依赖 $\xi,p$ 和局部常数。下面在 $-\sum\epsilon_j X_j^2$ 的倾斜下对这一个 $i$ 作比较。

采用[单中心二次式](../surplus/quadratic.md#一个单中心的二次式)的 $k,D_i$，$Y_{v+b}$ 表带全场权的普通端。记 $E_r=\min\{1,u^{-1/2}(s/r)^3\}$。有
$$
 \begin{aligned}
      k(Y_z)&\gtrsim g_s,&
      k(Y_{v+b})&\lesssim a_s,&
      D_i(Y_{v+b},Y_z)&\lesssim a_s b_s,\\
      k(S_j)&\lesssim_\xi a_s b_s\,p_j(i)^{1-\xi},&
      D_i(Y_j,Y_j)&\lesssim_\xi b_s^2 E_r^{1-\xi},&
      D_i(Y_z,S_j)&\lesssim_\xi a_s b_s^2 A_{ij}^{1-\xi}.
 \end{aligned}                                                     \tag{4}
$$
具体地，首行及次行前两项是[已保留真实远端的估计 (6)](budget.md#在远处比较中保留一枚实际普通端)，改用非均匀剂量。$D_i(Y_j,Y_j)$ 仍以[纯齐次场的双直配 (4)](budget.md#两条直配在纯齐次场中的上盖)作未倾斜上界。末项用[接回标记 (5)](../surplus/quadratic.md#回到原纵场的路)，以 $C\int T_i T_j e^{\epsilon\cdot T/2}\,d\mu_{z,v+b}$ 上盖。未倾斜质量正是 $a_s b_s^2 A_{ij}$。在 $i,j$ 切开，普通端、两枚二荷及实际场端的表有相容赋号，故指数较高时由[实际配偶 (2)](tilt.md#真路上的偶数枚切口)至多付 $C a_s b_s^2$。Hölder 即给末项。这里在每一对位置上先插值，之后才对 $i$ 用 (2)，因此没有把依赖 $i$ 的剂量放进一次路径的多位置矩中。

以 $z$ 作中间端，用[变分 (2)](../surplus/quadratic.md#一枚普通端作中介)和[旋转 (3)](../surplus/quadratic.md#旋转的接触项)，与[体窗估计](../surplus/distance.md#在第二座盒加入负纵向平方)一样代入 (4)。第一比值至多 $C/a_s$，第二比值至多 $C_\xi (b_s/a_s)\operatorname{Av}_{J'} w_j p_j(i)^{1-\xi}$。二次误差至多 $C_\xi b_s^3 E_r^{1-\xi}$。故
$$
       \operatorname{Av}_{j\in J'}w_j
                  \frac{\langle S_i S_j\rangle_\epsilon}{b_s^2}
        \lesssim_\xi
          \operatorname{Av}_{j\in J'} w_j
                [p_j(i)^{1-\xi}+ A_{ij}^{1-\xi}]
                         + E_r^{(1-\xi)/2}.                         \tag{5}
$$
由[逐对撤倾斜 (9)](tilt.md#保留纵色路时逐对撤去倾斜)，左边下界为 $c_\xi\operatorname{Av}_{J'} w_j\ell_{ij}^{1/(1-\xi)}$。这一步对随 $i,w$ 选取的倾斜逐份成立。对 $w$ 取上确界，得到
$$
       \left\|\ell_{i\cdot}^{1/(1-\xi)}\right\|_{L^m(J')}
        \lesssim_\xi
              \|p_\cdot(i)^{1-\xi}\|_{L^m(J')}
             +\|A_{i\cdot}^{1-\xi}\|_{L^m(J')}
             +E_r^{(1-\xi)/2}.
$$
升到 $m$ 次幂，对 $i$ 平均，用 (2) 得
$$
 \operatorname{Av}_{I,J'}\ell_{ij}^{\,m/(1-\xi)}
       \lesssim_\xi
          \operatorname{Av}_{I,J'}p_j(i)^{m(1-\xi)}
             +\operatorname{Av}_{J'} p_j(z)^{m(1-\xi)^2}
             + E_r^{m(1-\xi)/2}.                                   \tag{6}
$$

## 严格可和及回到原场

取固定的 $\xi>0$ 充分小，使 $m(1-\xi)^2>2$，置 $q=m/(1-\xi)>2$。对 (6) 的所有远处盒对求和，$z$ 在其可选小盒上平均，有界重叠如[保留一枚普通端](budget.md#求和及场端费用)。前两项由 $p_j$ 的远处常数上界及 $b\sum_i\langle S_jY_i\rangle\le2U_j$ 控制。每行至多付 $C s^3/u$。最后一项中
$$
        \sum_{\substack{r\ge s\\ r/s\text{ 为二幂}}}
               r^3 E_r^{m(1-\xi)/2}
               \ \lesssim\ s^3 u^{-1/2}.
$$
在 $r/s\le u^{-1/6}$ 用一，之后按幂次严格大于三的尾求和。因此
$$
          \sum_{\substack{i,j\in Q_R\\|i-j|_\infty>200s}}
                      \ell_{ij}^q
                     \lesssim V s^3/u,\qquad V=|Q_R| .             \tag{7}
$$
而[内区行和 (10)](row.md#磁化门槛变化时)给 $\sum_{i,j\in Q_R}\ell_{ij}\lesssim V s^3 u^{-C}$。这里用的是在整个内区额外补场后的行和，允许磁化门槛随 $u$ 变小。插值得
$$
        \sum_{\substack{i,j\in Q_R\\|i-j|_\infty>200s}}
                 \ell_{ij}^2\lesssim V s^3 u^{-C'} .              \tag{8}
$$
各项可先在足够大的自由盒施行。行和若在全格极限表述，证明中双直配上盖只需纯齐次 $b$ 的有限位置对，先把这些上盖在大盒放宽，再用 (7)–(8)。在 $0\le v\le h$ 间常数可统一。没有在依赖于整体体积的场值上交换穷竭极限。

将[补场求和](budget.md#求和及场端费用)中的 (9) 换为 (8)，其余近对仍用[近远分组](../surplus/window.md#近对与远对)。于是对 $A_b=\sum_x d_x m_x(h+b)$，有某个固定 $C'>0$ 使
$$
               \mathcal D\lesssim
                  u^{1/5}+u^{-C'}(A_b/J^3)^{1/4}.
$$
这里仍仅对有限图上的导数积分后取极限，补场的撤去用[局部二荷扰动 (3)](budget.md#补入的场)。记 $\tau=\mathcal B/J^3$，有支撑条件时改用 $\tau=\mathcal A/J^3$。若 $0<\tau\le1$，由同文末段的场总量估计有 $A_b/J^3\lesssim\sqrt\tau$。取 $u=\tau^{1/[16(1+C')]}$，即得 (1)，例如 $\eta=1/[80(1+C')]$。$\tau=0$ 及 $\tau\ge1$ 由连续极限及原图局部上界即可。

本页的 $J^3$ 是内区体积除以一座 $s$ 盒的体积。式 (1) 测量的是选定纵场的变动。若给硬面施加的场直接计费很大，仍需另找与硬面传递等价且在该总量以下的改动。
