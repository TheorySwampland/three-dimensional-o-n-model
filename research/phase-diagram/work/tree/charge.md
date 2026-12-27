# 冻结圆周多对二点的生成树代价

研究推导，待复核。三维最近邻零磁化点，任意固定 $N\ge3$。取原零场平移不变态 $\pi$，记 $Z_x=X_x+\mathrm iY_x$，$r_x=|Z_x|$。给定 $r$ 后用原强度 $\beta r_i r_j$ 的自由圆周，$G^r(i,j)$ 为单位点积，可取任意有限子图或全格自由极限。不同点对也可取不同子图。

对有限位置集 $T$，记
$$
             w(T)=\min_{\mathcal T}\sum_{ij\in\mathcal T}
                                      \log(1+|i-j|_\infty),
$$
最小化遍历 $T$ 上的生成树，单点代价为零。取任意连接整个 $T$ 的 $m\ge1$ 对有序端点组成的表 $E$，重复允许。每个二的幂 $k\ge1$ 均有
$$
 \boxed{\quad
    \pi\left[\left(\prod_{ij\in E}G^r(i,j)\right)^{k^2}\right]
       \le (Ckm)^{Ckm}\exp\big(-k w(T)/4\big).
       \quad}                                                       \tag{1}
$$
关键是代价衡量整份表的空间散布。即使两相邻段共用一个位置，仍能防止高荷在每个小尺度的接点全部相消。

## 选哪些点对上荷

对 $t\ge0$，在 $T$ 中连接所有距离满足 $\log(1+|i-j|_\infty)\le t$ 的两点，所得分量数记为 $n(t)$。按距离从小到大加入不成圈的边就有
$$
                       w(T)=\int_0^\infty(n(t)-1)\,dt.
$$
从 $E$ 中逐份独立以概率 $1/2$ 选边。若 $n(t)>1$，每个分量在原表中至少有一条跨分量边，故被选中的跨出边数为奇数的概率恰为 $1/2$。可以固定一份子表 $E'$，使这种奇分量数 $o(t)$ 满足
$$
                           \int_0^\infty o(t)\,dt\ge w(T)/2 .
$$
给 $E'$ 中的每一对任选方向，在两端各放 $k$ 枚正、负标签。对任意正负标签的完全匹配，每个奇分量至少有 $k$ 枚未能内部匹配的标签，因净荷是 $k$ 的奇数倍。因此距离超过 $t$ 的匹配对至少有 $k o(t)/2$ 个，这里距离按对数尺度。积分后任一匹配的总对数长度都至少 $k w(T)/4$。这个下界同时适用于所有方向。

## 返回真实多点矩

先在大偶周期上给定半径，角度记为 $\theta$。由增图，可以给各点对都用同一周期的完整圆周图。略去 $E\setminus E'$ 的因子，再用[角度整倍下界 (5)](../anisotropy/clock.md#角度的整数线性形式)和 Ginibre，有
$$
    \left(\prod_E G^r(i,j)\right)^{k^2}
       \le\prod_{ij\in E'}\langle\cos(k\theta_i-k\theta_j)\rangle_r
       \le\left\langle\prod_{ij\in E'}\cos(k\theta_i-k\theta_j)\right\rangle_r .
$$
最后的读数是所有方向的平均，每个方向对应的角荷矩非负且随各半径增加。可以在每一枚标签处乘回实际长度，只付 $C^{Ckm}$。确实指定其余半径时该点长度在 $[1/2,1]$ 的概率一致离零，且该条件角矩递增。按点重复即可。用局部弱收敛传到 $\pi$，左边先用固定有限子图，再用单调收敛。此过程不要求整份半径表有格条件。

记 $h=k|E'|$，正负两份位置表为 $p_1,\ldots,p_h$ 和 $q_1,\ldots,q_h$。最后只须估实际
$\pi\prod_i Z_{p_i}\bar Z_{q_i}$。由有限指派问题的对偶，存在实数 $a_i,b_j$ 使
$$
      a_i+b_j\le\log(1+|p_i-q_j|_\infty),\qquad
                      \sum_i(a_i+b_i)\ge k w(T)/4 .
$$
对每一枚标签分别代入正权 $e^{a_i}/\sqrt h,\ e^{b_j}/\sqrt h$，用[两个符号的源上界 (3)](../../../ising-to-o-n/work/os/angular.md#两种标号和自相关的消除)。实际点积分量核由[零磁化点的红外界](../../../ising-to-o-n/work/continuity/maximal.md)至多为 $C/(1+|p_i-q_j|_\infty)$，故指数上界至多 $e^{Ch}$。左边级数系数非负，抽取所有标签各一次得
$$
           \pi\prod_i Z_{p_i}\bar Z_{q_i}
                     \le e^{Ch}h^h e^{-k w(T)/4}.
$$
允许重合，因标签始终分别编号。空表直接读为一。综上证得 (1)。

## 同时限制一批序列

令 $L=\log(eR)$。给定固定 $A>0$，有 $c>0,C_A$ 使除概率 $e^{-A L}$ 外，对 $Q_{2R}$ 内每一列 $v_0,\ldots,v_j$，$1\le j\le L$，有
$$
     \boxed{\quad
       \prod_{i<j}G^r(v_i,v_{i+1})
           \le \exp\big(C_A L+C_A j\log(ej)-c w(\{v_0,\ldots,v_j\})\big).
       \quad}                                                        \tag{2}
$$
确实取 (1) 中固定的 $k$ 充分大，并取 $c=1/(8k)$。对位置列求和时
$$
    \sum_{v_0,\ldots,v_j\in Q_{2R}}e^{-5 w(\{v_0,\ldots,v_j\})}
                       \le C R^3(C j)^{Cj}.                          \tag{3}
$$
把重复位置用零长度边相连即可在编号点上计树。取遍树后从根向外求和，每条边只付 $\sum_{\mathbb Z^3}(1+|z|_\infty)^{-5}$。故由 Markov 和并界得到 (2)。单点情形也可在 (2) 中补入。
