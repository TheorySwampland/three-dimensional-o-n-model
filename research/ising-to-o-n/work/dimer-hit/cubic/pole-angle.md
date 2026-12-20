# 任意两端图的极点系数与条件均值比较

## 结论

取任意有限图，零场单位球面铁磁，$N\ge5$。写 $e=s_p,f=s_q,t=e\cdot f$，$g_{ij}=\langle s_i\cdot s_j\rangle$。对任意内点 $i$ 记
$$
             m_i=\langle s_i\mid e,f\rangle=x_i(t)e+y_i(t)f.
$$
以下结论也允许 $i=j$。不要求删去 $p,q$ 后 $i,j$ 分离。用[任意维球面 Lee–Yang 定理](../../continuity/cone-source.md)的锥管逼近，可得
$$
 \boxed{\quad
 N\operatorname{Cov}(t,m_i\cdot m_j)
         \le \mathbb E x_i\,\mathbb E y_j+\mathbb E y_i\,\mathbb E x_j
         \le g_{ip}g_{jq}+g_{iq}g_{jp}.
 \quad}                                                               \tag{1}
$$
可以将 $i,j$ 分别按任意非负权求和。这里和下文均用整图诱导的两端角分布。若两侧分离，条件协方差消失，即为[分离时的锐系数](divider.md)。一般情形剩余的量是
$$
 N\operatorname{Cov}\!\left(t,\
       \operatorname{tr}\operatorname{Cov}(s_i,s_j\mid e,f)\right).
                                                                         \tag{2}
$$
(1) 不足以直接给出一般图上两键的锐比较。

## 保持旋转的多项式逼近

先假定所有内点与 $p,q$ 的耦合 $A_i,B_i$ 都严格正，最后由连续性取极限。内图配分视为各点向量场 $h_i$ 的函数。按[锥管逼近的单点式 (4) 及边作用 (5)](../../continuity/cone-source.md)构造实多项式 $P(h)$，省略逼近下标。采用各向同性边，即每条边使用
$$
 \exp\!\left(\tfrac12 J_{ij}\sum_\ell
                         (\partial_{h_i^\ell}+\partial_{h_j^\ell})^2\right)
$$
作用于单点多项式的乘积。齐次变量在每一步可留到最后取一。多出的同点项在极限只给正常数。这些多项式保持共同正交变换不变，并在固定任一轴作 $h_{i0}=-\mathrm i X_{i0}$、其余 $h_i'=X_i'$ 后，成为实系数、在
$\operatorname{Im}X_{i0}>|\operatorname{Im}X_i'|$ 上无零点的多项式。它们和每个固定阶的导数在紧集上一致收敛到相应实际积分及导数，均含同一个正倍数。

代入 $h_i=A_i e+B_i f$。写 $K(t)=P(h)$，
$$
         \nabla_{h_i}P(h)=K(t)\big(x_i(t)e+y_i(t)f\big).
$$
本节暂用同一符号表示多项式对应量。$K,K x_i,K y_i$ 都是多项式，因为在上述构造中各项仅需收缩欧氏指标，保留一条腿时只剩 $e,f$。它们在 $z=(1+t)/2$ 上的幂系数非负。对 $K,K y_i$，仍用[给一条腿的有效角核](divider.md#给一条腿的有效角核)的复代入
$$
       e=X+z(Y+\mathrm i Z),\qquad f=-X+Y-\mathrm i Z .
$$
此处 $X,Y,Z$ 表示三根单位正交轴。内图只在 $X$ 方向有固定实场，另外两轴的正、负荷源是 $z A,B$。用[平面荷的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)，其中对正荷源的第 $i$ 项微分给 $2K y_i$。交换两端得 $K x_i$。取充分靠后的逼近，$K(-1)>0$。$pq$ 若有直接耦合，暂不计入 $K$，最后将它以多项式 $(1+J_{pq}(1+t)/m)^m$ 乘入角权，不影响 $x_i,y_i$。

## 实极点上的 Lorentz 锥

先在多项式层次证明
$$
 \begin{aligned}
 K(t)&=K_0\prod_k(t+\rho_k),\qquad \rho_k>1,\\
 x_i(t)&=\sum_k\frac{a_{ik}}{t+\rho_k},\qquad
 y_i(t)=\sum_k\frac{b_{ik}}{t+\rho_k},\\
 a_{ik},b_{ik}&\ge0,\qquad
              a_{ik}^2+b_{ik}^2\le2\rho_k a_{ik}b_{ik}.
 \end{aligned}                                                        \tag{3}
$$
$K_0>0$，重根可将剩数等分给各副本。直接耦合因子新增的极点可赋零剩数。

取 $Z$ 为锥管的时间轴。实 $t$ 下，上述复代入在实坐标 $(\mathrm i h_Z,h_X,h_Y,\ldots)$ 中为
$$
         e=(-z,1,z,\ldots),\qquad f=(1,-1,1,\ldots).
$$
$t$ 减小是闭未来锥方向，因各点增量是 $A_i(1,0,-1,\ldots)/2$ 的正倍数。锥管无零性及实系数保证 $K$ 实根，边界方向可由开锥逼近或先加任意小的开锥虚部。非负系数和 $K(-1)>0$ 又说明根都严格小于 $-1$。

对任一闭未来锥方向 $v$，在当前代入上考虑
$$
                        -D_v\log P .
$$
这是 $t$ 的实有理函数，在上半平面虚部非正。事实上在变量 $w=-t$ 的上半平面，再沿 $v$ 增加上半平面参数 $s$，得到二元实稳定多项式或零，后者已排除。对 $s$ 的对数导数在 $s=0$ 虚部非正，这可对固定 $w$ 按 $s$ 的各根求和。按实系数共轭回到 $t$ 即得结论。因此在实极点都是一阶，剩数非负。这里若有高阶极点，其首项在上半圆邻域的虚部必变号。

取 $v$ 只在 $i$ 处非零。变换后 $D_v\log P$ 的三个分量组成
$$
          (z x_i-y_i,\ x_i-y_i,\ z x_i+y_i).
$$
所有实方向是闭未来锥的线性组合，所以 $x_i,y_i$ 在每个根处至多一阶。令 $z_k=(1-\rho_k)/2$，由所有 $v$ 的剩数符号知
$$
 b_{ik}-z_k a_{ik}\ge
       \sqrt{(a_{ik}-b_{ik})^2+(z_k a_{ik}+b_{ik})^2}.
$$
因 $z_k<0$，这就给出 (3) 最后一行。无多项式部分可由两端转动得到：
$$
       K'/K=\sum_i A_i y_i=\sum_i B_i x_i .
$$
这是对 $e$ 或 $f$ 的球面切向微分，作为有理恒等式也适用于 $t>1$。左侧在正无穷处趋零，右侧各项非负且 $A_i,B_i$ 都严格正，故各 $x_i,y_i$ 都趋零，(3) 得证。

## 两个不同的极点

把 (3) 的每一对单项代入 (1) 左边。单项 $x=a/(t+\rho),y=b/(t+\rho)$ 仍满足[分离图中的微分界 (2)](divider.md#给一条腿的有效角核)。确实两条微分不等式都恰好等价于 $a^2+b^2\le2\rho ab$。此外若所选两项来自两个不同的根因子，则
$$
           K(t),\quad \frac{K(t)}{t+\rho_k},\quad
           \frac{K(t)}{t+\rho_k}\frac1{t+\rho_l}
$$
全都不减且对数凹，因为是正线性因子的乘积。直接边权的多项式一并计入 $K$ 仍然如此。故可原样使用[交叉项](divider.md#交叉项)和[平行项](divider.md#用平行项支付变化量)的比较。那里分离只用来保证上述因子性质。得到该对单项的上界正是相应的期望乘积之和。

## 同一极点

令 $K=(t+\rho)K_-$，$L=1/(t+\rho)$。按 $K_-$ 归一化的角分布用 $\mathbb E_-$ 表示，记
$$
 b=\mathbb E_- t,\quad v=\mathbb E_-(t-b)^2,\quad
 q=\mathbb E_- L,\qquad r=\mathbb E t=b+v/(\rho+b).
$$
此处的 $\rho$ 是极点参数。因 $K_-$ 不减且对数凹，$b\ge0$，$Nv\le1-b^2$，而
$\operatorname{Cov}_-(t,t^2)\ge0$。后一条只须给定 $|t|$，因偏向正号的程度随绝对值不减。

关键估计为
$$
        N\operatorname{Cov}\big(t,(t+1/\rho)L^2\big)
                    \le (\mathbb E L)^2.                             \tag{4}
$$
为证它，用 $\mathbb E L=1/(\rho+b)$，直接计算
$$
 \begin{aligned}
 (\rho+b)^2\operatorname{Cov}\big(t,(t+1/\rho)L^2\big)
  &=-v+(\rho-1/\rho)
       \left[\mathbb E_-\frac{(t-b)^2}{\rho+t}+v q\right]\\
  &\le v-\frac{\operatorname{Cov}_-(t,t^2)}{\rho}
   \le \frac1N .
 \end{aligned}
$$
第一行用 $(t+1/\rho)L=1-(\rho-1/\rho)L$ 和
$\mathbb E_-[(t-b)^2 L]=(\rho+b)^2 q-(\rho+b)$；第二行只用
$(\rho-1/\rho)/(\rho+t)\le1-t/\rho$。

写本根的两对剩数为 $a_i,b_i$ 和 $a_j,b_j$，令
$A=a_i a_j+b_i b_j,\ B=a_i b_j+b_i a_j$。由 (3) 得 $A\ge B/\rho$。事实上每个非零剩数对满足
$$
       |a_i-b_i|/(a_i+b_i)\le\sqrt{(\rho-1)/(\rho+1)}
$$
再把两式相乘即得。该根的均值内积贡献为 $(A+Bt)L^2$，其中 $(A-B/\rho)L^2$ 不增，余下用 (4)，得到
$$
         N\operatorname{Cov}(t,(A+Bt)L^2)\le B(\mathbb E L)^2.
$$
这正是两个期望乘积的相应贡献。

将所有单项相加后，令多项式逼近趋于真配分函数。分母在 $[-1,1]$ 一致有正下界，故各期望收敛。最后令人为补入的正耦合趋零，得 (1) 第一条。第二条由 $g_{ip}=\mathbb E(x_i+t y_i)\ge\mathbb E x_i$ 等四式得到。

## 为何不能略过条件协方差

取 $p,q$ 有固定正耦合。另接 $i$ 到 $p$，$j$ 到 $q$，两条强度严格正，再加小耦合 $\epsilon C_{ij}$。给定两端时在 $\epsilon=0$，$i,j$ 独立。对 $\epsilon$ 取一阶导数，条件协方差矩阵的导数是两个单点协方差矩阵的乘积。若这两个单点的纵、横方差分别为 $H_i,T_i$ 与 $H_j,T_j$，则该乘积的迹为
$$
           \mathrm{const}+(H_i-T_i)(H_j-T_j)t^2 .
$$
其中 $H_i<T_i$、$H_j<T_j$，由单点场的球面分部积分或[球谐估计](angle.md#球谐估计)中的严格情形得到。未加 $\epsilon$ 时 $t$ 的分布为正指数倾斜，$\operatorname{Cov}(t,t^2)>0$。由于零阶的条件协方差恒零，总体角分布的导数在 (2) 的一阶项不出现。因此 (2) 对小正 $\epsilon$ 严格正。要完成全图上界，尚须保留 (1) 中的余量或另行抵消。
