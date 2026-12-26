# 隐去两轴时的短桥、振幅响应与真实二荷

**研究推导，待复核。** 在[割内振幅](../onset/radius.md)中取 $m=N-2$，保留该处的 $U,f,H_A,B_{Ai},h_{Ai},T_{Ai}$。固定有限 $N\ge3$，三维最近邻零场，先在偶周期磁化率端点取周期热力学极限。这里不用 W。将[短桥估计](../../../../phase-diagram/work/contraction/annulus.md)改为在每个尺度用真实二荷。高阶版本也可保留多个不同的内点。

## 结论

取 $\rho>0$，置
$$
           b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\qquad
           b(d)=\max_{1\le l\le d} (l/d)^\rho b_l,
       \qquad \nu_k=2^{-k}\sum_{\sigma\in\{\pm1\}^k}
                                |\sigma_1+\cdots+\sigma_k|.
$$
$z$ 由两根未见轴构成。取 $i\in S_A$，$d\ge1$ 使 $i+Q_d\subset S_A$。则
$$
  \boxed{\begin{aligned}
   \mathbb E |B_{Ai}|
       &\le C_\epsilon b(d)^{1-\epsilon},\\
   \mathbb E |B_{Ai}|^k
       &\le C_{k,\epsilon}
              \left(d^{2k} b(d)^{k+\nu_k}\right)^{1-\epsilon},
                                    &&k=1,2,\ldots,\\
   \mathbb E T_{Ai}^{n^2}
       &\le C_n b_R^{n/2},         &&n=2,3,\ldots .
  \end{aligned}}                                                     \tag{1}
$$
这里 $0<\epsilon<1$，最后一式与 $i$ 在内盒的位置无关，只用到 $R$ 是所引稿的二荷纪录。首两式可把右边的幂 $1-\epsilon$ 改成一次，再分别乘 $\log^{1/2}(2+d)$ 与 $\log^{k/2}(2+d)$。

举例，由第一式与 $k=3$ 的第二式插值到 $4/3$，再用 $n=2$，有
$$
         \mathbb E|B_{Ai}h_{Ai}T_{Ai}|
              \le C\sqrt{\log(2+d)}
                 \,d^{3/4} b(d)^{19/16} b_R^{1/4}.                  \tag{2}
$$
这里流入的 $h_{Ai}$ 只用了模至多一。若 $d\asymp R$，$\rho$ 取二荷纪录的指数，且 $b_R\lesssim R^{-\lambda}$、$\lambda>12/7$，(2) 比一次短桥的 $b_R$ 还有幂次增益。尚不能据此将 $R^3$ 个点的总和压至零。

## 一次短桥改用二荷

先在充分大偶周期图上。为简洁略去 $A$，给出所有可见自旋，令 $q_j=1-|V_j|^2$，$\mathcal K(j,l)$ 为给定全部 $q$ 后 XY 图的物理复二点。令 $\mathcal K_S$ 只用内盒的自由图。记
$$
      D_{il}=\frac{\mathcal K(i,l)-\mathcal K_S(i,l)}{q_i}
                        \quad(l\sim i),\qquad
      \Delta_i=\sum_{l\sim i}D_{il}.
$$
按[条件角图的短桥 (4)–(5)](../../../../phase-diagram/work/contraction/annulus.md#条件角图的短桥)，
$$
  0\le D_{il}\le q_i^{-1}\mu^{q,2}_{il}\{\text{访问 }S^c\},\qquad
       B_i=-\tfrac{\beta_*}{2}
                  \operatorname{Cov}(U^1,\Delta_i\mid\mathcal F_A).
                                                                    \tag{3}
$$
给出全部可见坐标后，$Y$ 的报告似然只含可见轴，故角图不受影响。减掉的 $\mathcal K_S(i,l)$ 只依赖割内振幅，已由 $\mathcal F_A$ 给出。直接对含 $Y$ 但已去掉内盒可见图的积分求导，就和上述短桥公式相同。$D_{il}$ 也有固定常数上界，由在 $q_i=0$ 处消失的角二点对 $\sqrt{q_i}$ 作一次差商即可。

对 (3) 的路径上界积分，按[短桥一次矩](../../../../phase-diagram/work/contraction/annulus.md#一次矩与预测)可先去掉 $q_i^{-1}$，只损失常数。确实在含端点半径的未归一路径权的配对展开中，每个单项式在 $i$ 处至少有 $q_i$ 的一次幂。对任意 $k\ge1$，单点先验中 $q_i^{k-1}$ 和 $q_i^k$ 的积分比一致有界，其余局部权在改变一颗星时只付固定倍数。再用[两块染色](../traceaxis/color.md#一份公共的底层测度)，把角图桥的平均换成原图的普通桥。

将 $S^c$ 的访问限制改为六张坐标面之一的访问，各面离 $i$ 约为 $d/2$，同时接上其周期对置面。用[二阶球谐的镜面比较 (4)](../../continuity/real-wick.md#反射图和二阶球谐)，该面质量的平方至多为固定常数乘
$$
      \left\langle D(i,l):D(\theta i,\theta l)\right\rangle ,
\qquad D(i,l)=\tfrac12(s_i s_l^\top+s_l s_i^\top)
                      -(s_i\cdot s_l)I/N .
$$
给定该面的自旋时，$D$ 的条件均值仍为对称无迹阵，故该内积也是 $C_N\langle z_i z_l\bar z_{\theta i}\bar z_{\theta l}\rangle$。这是全局转动投影到任意两轴得到的恒等式，或用均匀球面四阶矩计算。把 $l,\theta l$ 的两枚标签分别移到 $i,\theta i$，[一格移动](../continuation/velocity.md#指定步的删边)各只付固定倍数。先送周期，得
$$
                      \mathbb E\Delta_i\lesssim b(d).                \tag{4}
$$
$d$ 在固定有界范围内直接用常数界即可。

## 多点及更高次

给定固定数目的互不相同的内点 $i$，分别取整数 $d_i\ge1$，使 $i+Q_{d_i}$ 都在内盒且这些立方体两两不交。对给定的正整数 $k_i$ 有
$$
        \boxed{\qquad
          \mathbb E\prod_i\Delta_i^{k_i}
                   \le C\prod_i d_i^{2k_i}b(d_i)^{k_i+\nu_{k_i}} .
              \qquad}                                               \tag{5}
$$
这里各档距离可以不同。对固定有界的小 $d_i$ 可直接以常数代替对应因子，故只须说明所有 $d_i$ 都比各重数足够大。

先将每个 $\Delta_i$ 放大为一份 $D_{il}$ 乘六，在有限邻点选择上求和。按[分环估计 (6)](../../../../phase-diagram/work/contraction/annulus.md#一根长度很短的边如何支付远处的多次标记)，给 $i$ 分 $k_i$ 个互有定比例间隙的厚环，均在半径 $d_i/4$ 至 $3d_i/4$ 之间。对每个环 $D$，用无半径的角矩 $C_q$，有
$$
    D_{il}\le \frac C{d_i}\sqrt{\frac{q_l}{q_i}}
                             \sum_{x\in D} C_q(i+l-2x).
$$
为每一份因子选出 $x_{ia}$。全部选出以后，按同处的局部升半径和[两份角图的和差比较](../slow/angle.md#有限图)，对给定的点表，其振幅平均至多为固定常数乘
$$
  \prod_{\sigma}
      \left\langle\prod_i z_i^{h_i} z_{l(i)}^{h_i}
                      \prod_a z_{x_{ia}}^{-2\sigma_{ia}}\right\rangle^
                         {2^{-\sum_i k_i}},
               \qquad h_i=\sum_{a=1}^{k_i}\sigma_{ia}.
$$
此处 $h_i$ 只是净荷，负次数按共轭读，$\sigma$ 遍历全部符号。上述平均已计入各份 $\sqrt{q_l/q_i}$，尚未计各份 $C/d_i$。处理逆半径时升高全部指定点的平面半径至一，角矩未归一分子中每个 $i$ 的次数至少为 $k_i$。再用固定有限点的局部换位及先验正概率把半径恢复，正是分环稿 (7)–(8) 的推导。各位置的系数和局部重数费用只依赖总重数和固定模型。

把 $l(i)$ 的 $h_i$ 枚同号标签移至 $i$。此时每处净荷若非零至少为二，在各自的组内到其它点的距离至少 $c\,d_i$，异组也有这个距离。由[分离高荷 (1)](../armmass/commonthird.md#结论)的第二种价格，第 $i$ 组至多付 $C b(d_i)^{k_i+|h_i|}$，因为 $b(\lfloor c d_i\rfloor)\le C_c b(d_i)$。对符号取几何平均使 $|h_i|$ 换成 $\nu_{k_i}$。每一环的体积与 $1/d_i$ 合计付 $C d_i^2$，得到 (5)。

由 (3)、(4)、(5) 和 $U^1,H_A$ 的一致小平方指数矩，得 (1) 前两式。具体在 $C_k\sqrt{\log(2+d)}$ 截去 $|U^1-H_A|$，由 $\Delta_i$ 有界可使余项小于任意指定的 $d$ 的负幂。取 $\rho$ 固定，有 $b(d)\ge d^{-\rho}b_1$，故余项可吸收。也可用 Hölder 并取高矩直接给出幂次版本。

## 另一根磁腿

将所用面窗的非负权连同 $1/\sqrt{g_R}$ 记为 $w$，在给定全部可见轴以后写 $L_i=\widehat{z_i\bar z_w}$，帽号表示角图期望，$T_{Ai}=\mathbb E[L_i\mid\mathcal F_A]/2$。由[角图递推 (3)](../continuation/budget/response.md#同一张角图上的递推)及 $|z_i|\le1$，令 $c=n(n-1)/2$，得
$$
           \mathbb E L_i^{n^2}
                \lesssim_n \langle z_i^n \bar z_w^n |z_w|^{2c}\rangle
                \lesssim_n V(w,w)^c
                         \langle z_i^n\bar z_w^n\rangle .
$$
末步在原图固定负源 $w$，用[同号逐腿比较](../reconnect/pin.md#钉点后的同号源)，每次加一枚 $w$ 只付 $V(w,w)$ 和固定阶乘比。这里 $V=\langle z\bar z\rangle$。同法添 $i$ 腿的导数比不增，故
$$
       \langle z_i^n\bar z_w^n\rangle
                \le C_n\langle z_i^2\bar z_w^2\rangle^{n/2}.
$$
最后把 $i$ 与 $w$ 在相距定标正距离的中间平面反射，用 Cauchy 得 $\langle z_i^2\bar z_w^2\rangle\lesssim b_R$，另一份反射因子只需 $V(w,w)$ 一致有界及磁四阶矩上界。对 $T_{Ai}$ 用 Jensen 即得 (1) 末式。
