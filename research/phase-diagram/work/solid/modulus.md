# 稀疏键强的确定性扰动与真实独立无序

研究推导，待复核。续[按端点权分班的到访界](ratio.md)。这里得到一个与盒体积无关的连续性估计。对三维 XY 上满足 $D<2p$ 的取样位置集，即使各键随机改动的分布彼此不同，负对数点积在其均值的平方根尺度上仍然集中。用到的是改后图的点积及真实键强。没有改变单点先验。

## 确定性比较

三维最近邻零场 XY，先在有限连通自由图上计算。键强都不超过 $\beta_c$，变动只在 $E$ 上，$E$ 内的键强取值在 $[a,\beta_c]$，$a>0$。记端点集为 $T$，任一半径 $l$ 的格盒内至多有 $C_0(1+l)^D$ 个 $T$ 中的点，$p<D$，其中 $p>1$ 取[全格点积的严格幂](../xy/endpoint.md#结论)。对非负且各自和为一的两端 $f,g$，写
$$
      G=G_J,\quad U=G f,\quad V=G g,\quad F=f^{\mathsf T}Gg,
       \quad Y=1-\log F,\quad b_e=\partial_{J_e}\log F.
$$
允许直接取两点。任给 $q>D/p$，记 $r=q/(q-1)$，有
$$
   \boxed{\qquad
       \sum_{e\in E} b_e^q\le C_q Y,\qquad
           |Y(J)^{1/r}-Y(J')^{1/r}|
                     \le C'_q\|J-J'\|_{\ell^r(E)}.
     \qquad}                                                        \tag{1}
$$
常数只用到 $a,p,D,C_0,q$ 及全格上界。若 $D<2p$，可以取 $r>2$，也可以取 $r=2$。这适用于[单个子层试验](onset.md#结论)的所有候选弱键，不要求匹配或横向均匀。

确实 $e=ij$ 时，由[四点配对](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)和 $G(i,j)$ 的单键下界，
$$
           0\le b_e\le C_a r_i,\qquad r_i=U_i V_i/F\le1 .
$$
对 $0<t\le1$，$r_i\ge t$ 要求 $U_i\ge tF$。按 $U_i$ 分为二进班，用[分班计数 (3)](ratio.md#给一列乘上不均匀端点权)的证明，此处第二端 $g$ 可任意，因为该处用的[到访式 (1)](ratio.md#一组两端点的到访二矩)本已允许两组权。得到
$$
        |\{i\in T:r_i\ge t\}|\le C t^{-D/p}(Y+|\log t|).
$$
对 $q t^{q-1}$ 积分并用度数界，得 (1) 第一式。对 $Y^{1/r}$ 的导数用 Hölder，沿两图间直线积分，即得第二式。无穷图及可和的权用自由穷竭，有限图中的权截断再归一即可。

## 从一张图出发的单侧差分

对 $J_e\ge u\ge a$，只把这条键换成 $u$ 后的图写作 $J^{e,u}$。有
$$
           0\le Y(J^{e,u})-Y(J)
                        \le C_a (J_e-u)b_e(J).                     \tag{2}
$$
事实上 $\partial_{J_e} F$ 乘配分平方后有非负系数展开，见[定向均值平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，故较小强度处的导数至多为原值的 $e^{2\beta_c}$ 倍。另一方面上节的 $b_e\le C_a$ 使这段上 $F$ 的比值有一致正下界，积分即得。因而若 $D<2p$，有
$$
   \sum_{e\in E}\left(\sup_{a\le u\le J_e}
             \frac{Y(J^{e,u})-Y(J)}{J_e-u}\right)^2
                                  \le C Y(J)                         \tag{3}
$$
其中相等时按导数取值。

## 独立无序的两侧尾

设 $D<2p$，在 $E$ 上独立取实际键强，允许原子。各键取值区间的长度至多 $h>0$，可以取 $h\le\beta_c$。令 $M=\mathbb E Y$。存在与各边分布无关的 $c,C>0$，对 $v\ge0$ 有
$$
 \boxed{\qquad
       \Pr\{|Y-M|\ge v\}\le
          2\exp\left[-c\min\left\{\frac{v^2}{h^2 M},
                                          \frac v h\right\}\right].
       \qquad}                                                      \tag{4}
$$
特别当 $h$ 足够小时，
$$
        0\le\log\mathbb E F-\mathbb E\log F\le C h^2 M .                \tag{5}
$$

以 $J^{(e)}$ 表独立重抽一条键，$Y'=Y(J^{(e)})$。由熵的张量化及单坐标上 $\operatorname{Ent}Z\le\operatorname{Cov}(Z,\log Z)$，
$$
   \operatorname{Ent}(e^{tY})
    \le \tfrac12\sum_e\mathbb E
                     [(e^{tY}-e^{tY'})t(Y-Y')].
$$
这里 $\operatorname{Ent}Z=\mathbb E(Z\log Z)-\mathbb EZ\log\mathbb E Z$。张量化也可直接把归一密度 $Z/\mathbb E Z$ 对乘积律的相对熵沿坐标取链式分解，每一步给定更多坐标只会增大条件相对熵的平均。因重抽前后可交换，只累加 $J_e\ge J_e^{(e)}$ 的一侧即可，此时 (2) 给 $|Y-Y'|\le C_a h$，并且可使用原图右侧的 $b_e(J)$。若 $|t|h\le1$，由 (3) 得
$$
    \operatorname{Ent}(e^{tY})
                 \le C_1 t^2 h^2 \mathbb E[e^{tY}Y].
$$
写 $A(t)=\log\mathbb E e^{tY}$，即 $(A(t)/t)'\le C_1 h^2 A'(t)$。在零与 $t$ 间积分，正负两侧都给
$$
             A(t)-tM\le
              \frac{C_1 h^2 t^2 M}{1-C_1 h^2 t}
                                  \quad (|t|\le c_1/h)
$$
只需取 $c_1$ 足够小。用指数 Markov 即得 (4)，取 $t=-1$ 给 (5)。

## 把均值键强降低二阶的费用

取各键均值组成确定性表 $\bar J$。若 $h$ 充分小，在变动键上用 $J^-_e=\bar J_e-C_2 h^2$，其余不动。取 $C_2$ 只依赖 $a,\beta_c$ 足够大，则
$$
     \boxed{\qquad
         \mathbb E F(J)\ge F(J^-),\qquad
               \mathbb E[1-\log F(J)]
                   \le (1+C_3h^2)[1-\log F(J^-)] .
        \qquad}                                                     \tag{6}
$$
确实其余键固定时，单键函数 $\phi(s)=F(J^{e,s})$ 满足 $\phi'\ge0$、$\phi''\ge-2\phi'$，仍由配分平方乘导数的非负展开。因此 $\phi(-\tfrac12\log v)$ 关于 $v>0$ 在所用区间凸。Jensen 给 $\mathbb E\phi(J_e)\ge\phi(-\tfrac12\log\mathbb E e^{-2J_e})$，后一个参数至少 $\bar J_e-C_2h^2$，由有界变量的二阶指数余项即可。依次平均各键得第一式，取 $h$ 小到 $J^-_e\ge a/2$。再由 (5) 及第一式得到 $(1-C h^2)M\le1-\log F(J^-)$，即第二式。

例如在一列图上，若 $F(J^-)\ge R^{-B}$，$B>0$ 固定，则对每个预定 $K$ 可取 $B'$ 足够大，使 $\Pr\{F(J)<R^{-B'}\}\le R^{-K}$，见 (4)。若 $h=o(1)$，对每个固定 $\epsilon>0$，$F(J)\ge R^{-B-\epsilon}$ 的例外概率已经低于任意固定 $R$ 的负幂。以上对数控制的是 $F$ 本身，尚未证明[单键改权 (3)](onset.md#匹配及亏量)所需的响应导数界。
