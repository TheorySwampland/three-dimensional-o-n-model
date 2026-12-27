# 两次真场之间以半径平方增量支付角流的 Gram 比较

研究推导，待复核。有限简单图，四分量，记
$$
     P_i=X_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i},\qquad
     Q_i=Z_i+\mathrm i W_i,\qquad a_i=r_i^2 .
$$
两块各有正紧区间内的普通键，$J_e$ 作用于 $P$，$K_e$ 作用于 $Q$，$J_e\ge K_e$。球面均匀先验，度一致有界。高场图加非负有界的 $\sum_i h_i X_i$，另一份为零场。分别以 $E_h,E_0$ 表其期望。写
$$
      D_i=E_h a_i-E_0 a_i\ge0,\qquad
      F_{xy}=E_h[P_x\cdot P_y],\qquad G_{xy}=E_0[P_x\cdot P_y],
$$
其中点积取复数两个实分量的内积。另记只带一头半径的
$$
     \widetilde F_{xi}=E_h[r_x\cos(\theta_x-\theta_i)],
           \qquad \widetilde G_{xi}=E_0[r_x\cos(\theta_x-\theta_i)] .
$$

## 结论

对每条真边 $ij$，存在实内积空间中的一族向量 $w,v_x$，$x\notin\{i,j\}$，满足
$$
 \boxed{\begin{aligned}
       \|w\|^2 &\le C(D_i+D_j),\\
       \langle w,v_x\rangle
          &=\widetilde F_{xj}\widetilde G_{xi}
                          -\widetilde F_{xi}\widetilde G_{xj},\\
       0\le\langle v_x,v_y\rangle
          &\le C G_{xy}(F_{xi}F_{yj}+F_{xj}F_{yi}).
 \end{aligned}}                                                      \tag{1}
$$
并且 $F_{xi}\asymp \widetilde F_{xi}$，$G_{xi}\asymp\widetilde G_{xi}$。这是[不同场的角 Gram 矩阵](../../../ising-to-o-n/work/xy-threshold/field.md#两个不同场的-gram-矩阵)在真实两块上的形式。主要区别是 $\|w\|^2$ 可以用半径平方、从而用**被动减键**作上盖，不用对真实角键响应截断次数。

## 只保留端点的权

有
$$
  \left|(E_h-E_0)[(1-a_i)P_i\cdot P_j]\right|\le C D_i .             \tag{2}
$$
在从零到高场的任一中间场，令 $H=\sum h_x X_x$，给定 $a_i=z$ 时记条件均值为 $f(z)=E_z H$。由[真边的条件导数](real.md#一条真边只损失一次截断次数)，
$$
     0\le\operatorname{Cov}_z(H,P_i\cdot P_j)\le C z f'(z).
$$
在两边乘 $1-z$ 后按真实表积分，就用 $C\operatorname{Cov}(H,a_i)$ 控制了条件协方差项。因 $f$ 非降，$a_i$ 密度与均匀律一致可比，阈值协方差控制 $\int_0^1 z(1-z)f'(z)\,dz$。另一个条件均值 $(1-z) E_z[P_i\cdot P_j]$ 模不超过一，故其与 $f$ 的协方差的绝对值也享有同一上界。沿场积分即得 (2)，不需要控制 $|H|$ 的大小。

另一方面，对任意模不超过一的 $L(a_i,a_j)$，
$$
                   |(E_h-E_0)L|\le C(D_i+D_j).                      \tag{3}
$$
高场表相对低场表的密度比递增，沿场积分条件均值即可。[有序最大耦合](band.md#只付同阶的对数)给每个点的改动概率至多为该点均值增量的常数倍，故 (3) 成立。此步的耦合只用于比较均值。下文的 Gram 矩阵中两份自旋相互独立。

## 无序半径对上的复指数

取独立高场和零场，后者以撇号区别。沿用[同步正核](synchronous.md#给定无序半径)的 $\mathcal U,\alpha,\eta$。任意整数荷 $u$ 配以任意有界实 $\mathcal U$ 测试 $b$，令形式向量 $e(u,b)$ 的双线性积为
$$
     \langle e(u,b),e(v,c)\rangle
               =E[b c \exp(\mathrm i u\alpha+\mathrm i v\eta)] .    \tag{4}
$$
它对实系数半正定。确实第一块指数多出的高场项写为
$$
            h_i(p_i^*+d_i^*\epsilon_i)
                 (\cos\alpha_i\cos\eta_i-\sin\alpha_i\sin\eta_i)
$$
用[真边展开 (2)](word.md#给定无序对后的读数)的记号。在平方范数中，两组实角积分仍相同，但因外测是复指数的实线性组合，角积分可以是纯虚。若第一块选中 $ss$ 的次数为偶，积分实；若为奇，积分纯虚而其平方的负号恰与 $ss$ 的负号抵消。其它权在号积分后非负，第二块的两个实积分照旧成平方。对称性由交换 $\alpha,\eta$ 可见。故商掉零空间得到实内积。对逐点同奇偶的 $u,v$，(4) 等于
$$
          E\left[b c
                \exp\left(\tfrac{\mathrm i}2 (u+v)\theta
                         +\tfrac{\mathrm i}2 (u-v)\theta'\right)\right].
$$
这些期望均为实数。对平方可积的 $b$ 可直接截断后取极限。

## 两个端点足以积分倒数

置
$$
   B^2=r_i r_i' r_j r_j'
                \left[(1-a_i)(1-a_i')+(1-a_j)(1-a_j')\right].
$$
把格点当作单位荷，取
$$
       w=e(i-j,B)-e(j-i,B),\qquad
                     v_x=e(2x-i-j,r_x r'_x/B).
$$
$B$ 和 $r_x r'_x$ 都只读无序对。两处的和不能在此计算中随意换成一处。事实上由算术几何平均，
$$
    B^{-2}\le \frac12\prod_{k=i,j}
                      \big[a_k(1-a_k)a_k'(1-a_k')\big]^{-1/2}.
                                                                    \tag{5}
$$
右边对两份真场表均可积，单坐标条件密度与均匀律一致可比即可。若只有一处的乘积，$a_i$ 在一端的所需逆矩将发散。

由 (4)，$\|w\|^2$ 等于
$$
   2\sum_{l=i,j}\big\{
       E_h[(1-a_l)P_i\cdot P_j] E_0[(1-a_l) r_i r_j]
           - E_0[(1-a_l)P_i\cdot P_j] E_h[(1-a_l)r_i r_j]\big\}.
$$
每一项用 (2)、(3) 即得 (1) 首式。混合积中 $B$ 约去，正好是 (1) 第二式。余下的积为
$$
 \langle v_x,v_y\rangle
    = E\left[B^{-2}r_xr_yr_x'r_y'
      \cos(\theta_x+\theta_y-\theta_i-\theta_j)
                          \cos(\theta'_x-\theta'_y)\right] .
$$
确实先给定两份表，两个角图独立，正弦均值都为零。相应的余弦均值非负，故可用 (5) 放大。

对每份表分别给定 $i,j$ 外的全部半径，角余弦均值在 $a_i,a_j$ 上逐个非降。积分时，$[a(1-a)]^{-1/2}$ 的加权积分在零端可直接用单调性放到中部，但在一端需另加一步。说明所用的界。若
$$
                   L(a_i,a_j)=\langle\cos(p\theta)\rangle_a
$$
且整张荷表的总绝对荷数有固定上界，则
$$
      \int L\prod_{s=i,j}[a_s(1-a_s)]^{-1/2}\,d\lambda_{\rm loc}
               \lesssim
           \int L\, r_i r_j\,d\lambda_{\rm loc}.                    \tag{6}
$$
这里 $\lambda_{\rm loc}$ 是给定外表后的局部真实表律。只须证明 $L(1,1)$ 至多为 $C L(1/2,1/2)$。对非负场，将场作为普通角图接至共同鬼点，再把该点也作自由角。令 $k$ 为普通标签总数，外部也计入，以下只需 $k\le4$。

依次把触及两处的有界条角边强度 $s$ 提高至多两倍。对任一有界荷数 $p$ 的未归一角积分 $Z_p$，
$$
                        0\le s\partial_s Z_p\le C_k Z_p .
$$
这正是[删边估计及净流尾](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)的中间结论，不要求 $s$ 下界。具体按该边净流 $n$，权为 $I_{|n|}(s)H_n$。当 $n>k+1$，翻转一条连接两组新增端头的迹给 $(n-k)H_n\le n^2 H_{n-2}$，负端同理。乘 $I_n(s)/I_{n-2}(s)\le s^2/(4n(n-1))$ 后，两边尾比在固定阶以后至多 $1/2$。故归一后的 $|n|$ 均值有固定上界。代入 $s I'_n(s)=n I_n(s)+s I_{n+1}(s)$ 即可。$s=0$ 的边保持零。沿正边积分，分母配分只会增加，得所需相对界。现在 (6) 左边至多为 $C L(1,1)$，右边在两坐标都超过一半时已有 $c L(1/2,1/2)$。这证明 (6)。

故 (5) 之后的零场因子至多为 $C G_{xy}$，高场因子至多为
$$
                    C E_h[P_x P_y\bar P_i\bar P_j] .
$$
把场接到一个新的球面点 $o$，新增边只在活动平面上作用。给它乘 $e^{-n |Q_o|^2}$ 并归一，$n\to\infty$ 后 $|P_o|=1$，再转动到正实方向。该单点因子在被动坐标上对数凹，可以用[两荷配对上界 (2)](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)。新增普通边的被动强度为零，仍满足最强平面假设。于是最后一式不超过
$$
                    C'(F_{xi}F_{yj}+F_{xj}F_{yi}).
$$
这给出 (1) 末行。对于 $\widetilde F,\widetilde G$，补入第二个端点半径只会减小读数，反向直接用角矩非负递增及单点条件密度下界即可。

## 两头相距时的单点界

若均值 $M_i=E_h X_i$，则
$$
                     M_i M_j\le F_{ij}\le 2M_i M_j+G_{ij}.          \tag{7}
$$
下界由 $X_i,X_j$ 的正关联及正弦二点非负。用上面的新点 $o$，取两枚同号腿都在 $o$，得到 $E_h[P_i P_j]=E_h[X_iX_j-Y_iY_j]\le2 M_i M_j$。最后证明 $E_h Y_iY_j\le E_0 Y_iY_j$。改以 $XZ$、$YW$ 两块条件化，每块较强的轴分别为 $X,Y$，故两块作用拆成和角、差角后系数均非负。条件下 $X$ 均值和 $Y_iY_j$ 均值相对第一块半径一增一减，表律有格条件。因此增场使 $Y_iY_j$ 期望不增。零场旋转对称给 $2 E_0 Y_iY_j=G_{ij}$，证毕。
