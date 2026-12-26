# 双白环下任意真盒读数的条件相关

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 取 W、U。用[同一张正精度计划](../paths/height.md#结论)和[普通桥条件比较](../separated/aperture.md#条件比较中的桥)。记
$$
           q=2\Delta,\qquad G(v)=E[s_0\cdot s_v],\qquad
           \chi_l=\sum_{v\in Q_l}G(v),\qquad g_l^2=\chi_l/l^3.
$$
用最大范数。以下先固定尺度比 $R$，再取所有依赖 $R$ 足够大的格半径 $l$。读数可随格距任意变化。

## 两个结论

令 $J$ 为预定至多 $k_0$ 个轴向格长方体的并，允许只有一格厚，允许整张坐标面。记 $X=s_J$。特别可给一张完整中面以及上下各一张任意大小的真角方片。取一只半径 $l$ 的格盒 $A$，另取 $m$ 只半径 $l$ 的格盒 $B_j$，$B=\bigcup_j B_j$。各 $B_j$ 的中心互距至少 $32l$，它们离 $A$ 中心至少 $Rl$，$R\ge32$。取
$$
                       F=F(X,s_A),\qquad H=H(X,s_B).
$$
允许另用公开独立计划及两端各自的私有随机数。两函数都可使用**全部已给的真角**。对任意 $\epsilon>0$ 及足够大的固定 $p=p(\epsilon)$，
$$
      \boxed{\quad
          E|\operatorname{Cov}(F,H\mid X)|
                    \le C_\epsilon\, m R^{-q+\epsilon}
                                           \|F\|_p\|H\|_p .
           \quad}                                                   \tag{1}
$$
有公开计划时并入 $X$。常数不依赖 $l,R,m$ 或各长方体的尺寸。无需把 $H$ 分成各盒函数的乘积。

还有以下有盖的版本。$A=Q_l$，$J$ 含水平整面 $z=0$，以及 $z=t,-t$ 上半径至少 $Rl/4$ 的同轴真角方片，
$$
                   \frac{Rl}{(1+\log R)^2}
                            \le t\le\frac{2Rl}{(1+\log R)^2}.
$$
$B$ 可以是 $Q_{Rl}$ 以外的**全部真角**。此时对任意 $N>0$，
$$
       \boxed{\quad E|\operatorname{Cov}(F,H\mid X)|
                      \le C_N R^{-N}\|F\|_4\|H\|_4 .
             \quad}                                                  \tag{2}
$$
$t$ 取整及上述各固定比例的小变动均无影响。若 $A$ 内仅用上侧真角，则下盖可省，反之同理。可把整面改为含它的整条水平真带。只给一面盖时，带内根已知，另一侧根仍由给定带后两侧独立来处理。这两式都是对实际样本的条件协方差取绝对值后平均。

## 白表与一条协方差恒等式

先取 $|F|,|H|\le1$，私有随机数可先积分掉。取充分小的固定 $\eta>0$，自然半径 $l_*=\lfloor l R^{-\eta}\rfloor$。在 $A$ 中心半径 $2l$ 到 $8l$ 的完整四倍环 $U$ 读一张独立白表 $Y$。第二组 $V$ 的选择如下。

* 对 (1)，在每个 $B_j$ 中心半径 $2l$ 到 $8l$ 的四倍环读白表，$V$ 为这些环的并。
* 对 (2)，用以原点为心、半径 $Rl/16$ 到 $Rl/4$ 的四倍环 $V$。取 $R$ 充分大使其离 $U$ 有正比例的 $Rl$ 间隙，且 $8l<t/2$。

第二组白表合称 $Z$。各环用独立的[平稳正精度计划](../paths/height.md#同一张计划)，都以 $l_*$ 为单位。记两组的逐点精度为 $u_x,v_y$，均在 $1/\chi_{l_*}$ 的固定倍数之间。用 $Y_a,Z_b$ 表按 Brownian 路径读到精度比例 $a,b\in[0,1]$，各噪声独立。计划也并入已知量，$F,H$ 不用这些新增计划。写 $\mathcal D_a=(X,Y_a)$，$\mathcal D_{ab}=(X,Y_a,Z_b)$，$\operatorname{Cov}_a,\operatorname{Cov}_{ab}$ 为给定对应资料的条件协方差。

对有界变量 $L,M$，从 $\mathcal D$ 开始独立给出一组精度 $w_z$ 的白表，至时刻 $a$ 的资料记作 $\mathcal D(a)$。有
$$
 \begin{aligned}
 \operatorname{Cov}(L,M\mid\mathcal D)
   ={}& E[\operatorname{Cov}(L,M\mid\mathcal D(1))\mid\mathcal D]\\
      &+\int_0^1\sum_z w_z E[
        \operatorname{Cov}(L,s_z\mid\mathcal D(a))
                \cdot\operatorname{Cov}(M,s_z\mid\mathcal D(a))
                                      \mid\mathcal D]\,da .
 \end{aligned}                                                       \tag{3}
$$
这是条件协方差分解和条件均值鞅的交叉等距，见[高斯路径的均值更新](../pressure/covariance.md#各给出对侧的整条路径)。向量变量逐坐标使用。

对 $F,H$ 先在 $U$ 用 (3)，再对 $\operatorname{Cov}_a(H,s_x)$ 在 $V$ 用 (3)。记
$$
      A_x=\operatorname{Cov}_a(F,s_x),\qquad
      B_y=\operatorname{Cov}_{ab}(H,s_y),\qquad
      C_{xy}=\operatorname{Cov}_{ab}(s_x,s_y).
$$
因为 $A_x$ 在第二次给表之前已经可读，三角不等式给
$$
 \begin{aligned}
 E|\operatorname{Cov}(F,H\mid X)|
  \le{}& E|\operatorname{Cov}_1(F,H)|\\
       &+\int_0^1\sum_{x\in U}u_x E[|A_x|\,
                                     |\operatorname{Cov}_{a1}(H,s_x)|]\,da\\
       &+\int_0^1\!\!\int_0^1\sum_{x\in U,y\in V}
                u_xv_y E[|A_x|\,|C_{xy}|\,|B_y|]\,da\,db .
 \end{aligned}                                                       \tag{4}
$$
式中随机精度在期望内理解，下文可统一换为确定上界。矩阵用 Hilbert–Schmidt 范数。

## 单根费用及两项余量

在两张表的支撑上只计 $z\notin J$，其余项恒为零。取 $\Delta<\nu<3/4$，记
$$
   d_z=\max(1,\min(l,\operatorname{dist}(z,J))),\qquad
   W_z=l/d_z,\qquad M_z=g_l R^{\eta\nu} W_z^\nu .
$$
对任意固定 $h\ge2$，
$$
          \|A_x\|_h\le C_h M_x,\qquad
          \|B_y\|_h\le C_h M_y,\qquad
          \|C_{xy}\|_h\le C_h M_x M_y.                             \tag{5}
$$
事实上在每个根处取半径 $\max(1,\lfloor d_z/16\rfloor)$ 的开格盒，临时给出盒外全部真角。用于 $A_x$ 或 $B_y$ 时，相应读数只在盒外。用于 $C_{xy}$ 时两盒互离。盒内只有已读到当前比例的匹配白表，用[匹配根矩 (4)](../witten/lattice.md#模型与位置)及正规变化，单根费用至多 $C_h M_z$。给出盒外再用条件 Jensen 撤回，条件均值的乘积用两倍矩阶，即得 (5)。这里允许 $J$ 穿过两环。对 $0\le c<1$，在边长 $L\ge l$ 的任意盒内有
$$
            \sum_{z\notin J} W_z^c\le C_{c,k_0} L^3,               \tag{6}
$$
求和只在该盒内。每张面的外侧厚度 $u$ 按 $O(L^2 u)$ 个点计即可。

第一项由[穿过硬角的正精度分隔 (1)](../paths/height.md#结论)及 Pinsker 得 $O_N(R^{-N})$，因为实际四倍环至少有 $cR^\eta$ 个自然单位。第二项先对全部位置、时间和样本一起用 Cauchy。其两个平方和按条件均值鞅等距满足
$$
 \begin{aligned}
    \int_0^1 E\sum_{x\in U} u_x |A_x|^2\,da
        &=\|E[F\mid X,Y_1]-E[F\mid X]\|_2^2\le1,\\
    \int_0^1 E\sum_{x\in U} u_x|\operatorname{Cov}_{a1}(H,s_x)|^2\,da
        &=\|E[H\mid X,Z_1,Y_1]-E[H\mid X,Z_1]\|_2^2\\
        &\le 2 I(s_B:Y_1\mid X,Z_1)
         \le C_N(1+m)R^{-N}.
 \end{aligned}                                                       \tag{7}
$$
第二次等距把第二组完整的 $Z_1$ 当作从开始就已给的资料。$Y$ 的噪声独立，仍是精度 $a$ 的实际滤波。对 (1)，逐盒揭露 $s_{B_j}$，在本盒的完整白环上使用分隔。先前的原盒及所有别环报告均在本环外，可作外端私有资料，$Y_1$ 也在外端。对 (2)，$Y_1$ 在大四倍环以内，全部 $s_B$ 在外端，此时令 $m=1$。若 $J$ 无界，可先截在大盒内再用有限端分箱的条件鞅，最后放开两端。

因此 (4) 的前两项任意快降，且未在同一根上按点使用两份 $W_x^\nu$。这一点在 $2\nu>1$ 时有用。

## 两枚根的比较

记 $\mu_{xy}$ 为质量 $G(x-y)$ 的普通桥。假设对所有 $x\in U,y\in V$ 所需的点对有
$$
              \mu_{xy}\{\gamma\cap J=\varnothing\}
                                      \le C g_l^2 L_R .
$$
由[普通桥的条件比较 (2)](../separated/aperture.md#条件比较中的桥)，丢掉两组白表折扣，得
$$
                        E|C_{xy}|\le C g_l^2 L_R .
$$
取 $0<\alpha<1$ 足够接近一，使 $\nu(2-\alpha)<1$。对 $|C_{xy}|^\alpha$ 用此一阶界，其余部分用 (5) 的充分高固定阶矩，得
$$
        E[|A_x|\,|C_{xy}|\,|B_y|]
           \le C_\alpha g_l^4 R^{2\eta\nu(2-\alpha)}
                    (W_x W_y)^{\nu(2-\alpha)} L_R^\alpha .           \tag{8}
$$
因为 $\chi_l/\chi_{l_*}\le C R^{3\eta}$，(6) 与 $l^3g_l^2=\chi_l$ 给 (4) 的第三项至多
$$
                C_\alpha R^{10\eta} L_R^\alpha
                        \begin{cases}m,&\text{在 (1) 中},\\
                                      R^3,&\text{在 (2) 中}.
                        \end{cases}                                 \tag{9}
$$

对 (1)，只需用全图 $G(x-y)\le C_{\epsilon'}g_l^2 R^{-q+\epsilon'}$，由[正规变化](../normalization.md#标度和指数)及全正边界上界即可。故可取 $L_R=R^{-q+\epsilon'}$，$\epsilon'>0$ 任意。先取 $\epsilon'$ 小，再取 $\alpha$ 接近一、$\eta$ 小，即得有界函数的 (1)。

对 (2)，从 $U$ 中的根出发，在走到切向半径 $Rl/32$ 前，回避 $J$ 的路必须一直留在相应半夹层中，因为两盖覆盖该半径，且 $8l<t/2$。终点在 $V$，若切向未出此半径而法向出到了 $Rl/16$，就已撞盖。用切向半径 $Rl/32$ 的夹层侧框作截面。由[辅助硬角盖内的串联](far.md#盖内不再看见白报告)或[夹层内的两端根](covariance.md#夹层与远端两项)，回避质量至多为
$$
              C(1+Rl/t)^3 g_{\lceil 2t\rceil}^2 e^{-c Rl/t}
                                 \le C_N g_l^2 R^{-N}.
$$
若仅给上盖而 $F$ 只用上端，在 (4) 的第二、三项对 $x$ 只计上半空间即可，因给定整面及逐点白表后两侧独立，故下侧 $A_x=0$。下盖单独使用同理。这证明 (2) 的有界版本。

最后对 (1) 先将右端两个 $p$ 阶范数归一，各函数截在 $R^{\epsilon/8}$，用有界版本的 $\epsilon/2$。取 $p$ 充分大，截断误差的二阶范数至多 $C R^{-q}$，足以用 Cauchy 付清。对 (2) 截在 $R^{N+1}$，四阶矩控制截断的二阶范数，主体取足够高的任意快降幂。证毕。

## 范围

本页的 $H$ 允许任意使用先前盒的联合记录。给定 $X$ 后，控制的是两个实函数的协方差，不能直接将它换成两端联合律相对条件独立律的总变差。若第一端仅输出一个二元符号，则由对第二端取条件符号，可控制此二元输出在增加第二端后的预测变化。
