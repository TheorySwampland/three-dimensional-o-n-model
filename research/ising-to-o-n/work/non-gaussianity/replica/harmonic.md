# 用额外平面点的高次谐波控制跨尺度的普通响应

**研究推导，待复核。** 三维最近邻零场铁磁球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的平移不变选态，先取热力学极限。设 $R=2^n$，$s_i=2^i$，$0\le i\le n$，$a_s=X_s/s^3$，$X_s=\sum_{Q_s}V(0,x)$。每档一枚非负普通窗 $F_i$，支在 $Q_{C s_i}(b)$，高度至多 $C/(s_i^3\sqrt{a_{s_i}})$。允许只取部分指标。不给 $s_i$ 加纪录条件。

取一对实轴 $z=s^1+\mathrm i s^2$，令 $a_x=|z_x|^2$，给定这份表的平面角图为 XY。记
$$
         G^a_{ij}=\langle z_{F_i}\bar z_{F_j}\rangle_a,\qquad
                G_{ij}=\mathbb E G^a_{ij}.
$$
其中带点下标的 $a_x$ 为实际的随机平方振幅，带半径下标的 $a_s$ 只是确定的普通窗单位。

## 结论

任意固定 $A,\eta>0$，存在 $C_0,H,\sigma>0$，使除概率 $O_A(2^{-An})$ 外，可删掉至多 $\eta n$ 个指标，余下全部满足
$$
                G^a_{ii}\le C_0,\qquad
                G^a_{ij}\le 2^{-\sigma |i-j|}\quad(|i-j|\ge H).    \tag{1}
$$
这里 $\sigma$ 允许很小。因而按充分大固定间隔分组后，每个子表上 $\sqrt{G^a_{ij}}$ 的非对角行和可以任意小。由[末图的支配 (1)](../slow/visit.md#结论)，同样的结论允许在扣完固定有限条实际路径的余图上抽取 $a$，允许任意固定幂代价的筛选，只须先提高 $A$。这里的主张只涉及这一次共同抽取。不要求 W。

## 确定的原图与随机的对角项

有
$$
                  G_{ij}\lesssim 2^{-|i-j|/2}.
                                                                    \tag{2}
$$
取 $i\le j$，对后窗用行和，得到 $C\sqrt{a_{s_j}/a_{s_i}}$，再用[普通盒和的尺度比较](../../large-charge/tensorhardy.md#轴值和与盒内和)。特别 $G$ 的算子范数有常数上界。由[多窗的指数矩证明](../slow/energy.md#多窗的有限图估计)，对某个固定 $t>0$，
$$
        \mathbb E e^{t\sum_iG^a_{ii}}
              \le\left\langle e^{t\sum_i |z_{F_i}|^2}\right\rangle
                                               \le C_1^{n+1}.
$$
中间式对两根实轴用 Cauchy 后分别取高斯积分即可。故以所需例外概率有 $\sum_i G^a_{ii}\lesssim_A n$，先删掉至多 $\eta n/3$ 个超过充分大 $C_0$ 的指标。

## 让每对窗各自传递任意固定的荷

给定互不相交的整数指标区间 $[i_l,j_l]$，$i_l<j_l$，$1\le l\le k$，记 $D=\sum_l(j_l-i_l)$。给定 $a$，对每个端点指标 $i$ 新添一枚独立的单位平面点 $e_i$，在原图的 XY 角律上乘
$$
                 \exp\left(\sum_i \Re(\bar e_i z_{F_i})\right)
$$
再归一。这里 $e_i$ 同时表示其单位复数自旋。记新期望为 $\langle\cdot\rangle_*$。若 $G^a_{ii},G^a_{jj}\le C_0$，则
$$
         \langle e_i\bar e_j\rangle_*\ge c_{C_0} G^a_{ij}.
$$
确实用 XY Ginibre 先删掉其它新点的耦合。两点分子的角度正展开中，只取两边各一次，贡献为 $G^a_{ij}/4$。分母至多 $\exp(C C_0)$，在给定两新点后将所有源的方向换成同向，再用[单窗高斯上界](../amplitude/tilt.md#一根外腿的高阶相对估计)。由[双图的 Ginibre 比较](../../infrared/charged.md#证明)，任意固定整数 $m\ge1$ 满足
$$
      \langle (e_i\bar e_j)^m\rangle_*
               \ge \langle e_i\bar e_j\rangle_*^{m^2}.
$$
这是对 $q=(m-1)(e_i-e_j),\,p=e_i-e_j$ 递用 $C(q+p)C(q-p)\ge C(q)^2 C(p)^2$，此处 $e_i$ 在标签表中指位置。

令 $\mathcal E$ 表上述区间的所有端点对角项均不超过 $C_0$，同时 $G^a_{i_lj_l}>2^{-\sigma(j_l-i_l)}$。条件角图的 Ginibre 给
$$
     \mathbf1_{\mathcal E}\,c_{C_0}^{k m^2}\,2^{-\sigma m^2D}
       \le\left\langle\prod_l\Re\big((e_{i_l}\bar e_{j_l})^m\big)
                                                   \right\rangle_* ,
                                                                    \tag{3}
$$
把多个余弦相乘时可反复展开成正系数余弦和。给定 $a$，增添各新点以后的相对配分至少为一，而 (3) 右侧分子非负。因此可上控为未归一的分子，然后按原图振幅律平均。

## 跨过各段的荷只在端点出现

在 (3) 右侧每段任选一个方向，在各新点上积分。所得是原图生成函数
$$
          Z(u,v)=\left\langle\exp\sum_i
                           (u_i z_{F_i}+v_i\bar z_{F_i})\right\rangle
$$
在 $u_i=v_i=1/2$ 处只保留指定次数差的所有项。每段的两个端点次数差为 $\sigma_l m,-\sigma_l m$，$\sigma_l=\pm1$。所有系数非负。对任意实数 $\phi_i$，以 $u_i=2^{\phi_i}/2,\ v_i=2^{-\phi_i}/2$ 取值，上述抽取量至多
$$
                2^{-m\sum_l \sigma_l(\phi_{i_l}-\phi_{j_l})} Z(u,v).
$$
各段不交，可令 $\phi$ 的斜率在各段为 $-\sigma_l/4$，其余处为零。对固定 $v\ge0$，同号 Rayleigh 给
$$
           Z(u,v)\le\exp\left(\sum_{i,j}u_iG_{ij}v_j\right)
                                   \le \exp(C_2 k) .
$$
第一步是[固定反端后逐腿上界](../reconnect/pin.md#钉点后的同号源)，第二步由 (2) 和 $\phi$ 的 Lipschitz 常数。只在选中的 $2k$ 个指标上开源。于是
$$
          \Pr(\mathcal E)
             \le \exp(C_2 k)c_{C_0}^{-k m^2}
                         2^{-(m/4-\sigma m^2)D}.                  \tag{4}
$$

## 剔除少数指标

只考虑剩余指标中长度至少 $H$、违反 (1) 的两端所成的区间。若这些区间的端点并集超过 $\eta n/3$，按长度从大到小贪心选择互不相交的区间，丢掉每次与之相交者。丢掉的区间均在某个选中区间的三倍放大内，故选出的 $D\gtrsim\eta n$。$k\le D/H$。先按 $A,\eta$ 取 $m$ 足够大，再取 $\sigma=1/(16m)$，最后令 $H$ 足够大，使 (4) 的前两个因子至多 $2^{mD/16}$。互不相交的区间列表至多 $2^{n+1}$ 种，按全部端点从小到大相邻配对即可。故所述事件概率为 $O(2^{-An})$。

删去这些端点，得到 (1) 对 $|i-j|\ge H$ 成立。对更近的档，保留 $G^a_{ij}\le C_0$ 即已足以按固定间隔稀疏化。下文只用此版本。
