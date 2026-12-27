# 先在有场角律下取符号，再撤去抽表时的场

研究推导，待复核。三、四分量零磁化发散点的原始周期表，记 $a_i=|\Pi_P s_i|^2$，$\lambda$ 是整张 $a$ 表的律。写 $\gamma=\beta+s$，$s>0$ 固定。在该表上另作激活平面的圆周图
$$
          \gamma\sum_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
                      +\sum_i(v\cos^2\theta_i+h\cos\theta_i).
$$
令 $c_i=|\cos\theta_i|,\ b_i=c_i^2,\ r_i=\sqrt{a_i}c_i$。注意本页 $r_i$ 是最后的单轴长度。给定 $a$ 后 $c$ 的律记为 $\nu_{a,v,h}$。给定 $a,c$ 后另抽普通边 $\gamma r_i r_j$、均匀单位号场 $h'$ 的 Ising，单位号均值记为 $m_i(c,h')$。

## 结论

固定 $0<v\le1$。对每个 $\epsilon,D>0$，有一座固定的立方体 $B$，使所有充分小 $h'>0$ 及随后充分大的周期上有
$$
    \boxed{\qquad
       \lambda\nu_{a,v,0}
         \{\max_{i\in B}r_i m_i(c,h')<(h')^\epsilon\}\le(h')^D .
              \qquad}                                                \tag{1}
$$
这次的外层 $\lambda$ **没有**原[两次抽表](../enhancement/sign.md)中的互补平面减键。内层抽表在 (1) 中无场。下文先让它带场，因而不需要由正场反推相对负矩的零场角二点。

## 有场的内层

先证给定 $v_0>0$，对 $v_0\le v\le1$、任意 $\epsilon_1,D_1>0$，有固定 $B$ 使
$$
              \lambda\nu_{a,v,h}
                   \{\max_{i\in B}r_i m_i(c,h)<h^{\epsilon_1}\}
                                      \le h^{D_1}.                   \tag{2}
$$
这里条件角图中的真实符号场为 $h c_i$，第二次计算 $m_i$ 可增为 $h$。

说明[两层改动费用](../bypass/cost.md)在此处的适用性。

* $a_i$ 的先验在四分量是均匀律，在三分量是 $\operatorname{Beta}(1,1/2)$。后者在零端仍与均匀律可比，首档质量有正底，故[分档比较](../bypass/tilt.md#对数分档)中各档的参考质量仍一致可比于 $\exp(-2A_i-C_i)$，提高一档仍可用条件分位数。各处把很小的 $a_i$ 升到 $[1/2,3/4]$ 时，所需密度比较也不变。其余应用只须有界局部作用、正底和对数矩。
* 对固定 $a$，原来的两份符号配分现在第一份多场 $h c_i$。把该场接到固定鬼点，相当于新增确定强度 $h$ 的星边再乘 $c_i$，鬼点长度为一。因而条件密度、两坐标混合偏导的[星比较](../enhancement/sector.md#结论)均不变。将 $a_j$ 提高再令 $b_j=1$ 或零的[条件序 (6)](../bypass/cost.md#把第一张表上的小长度补回去)仍成立，第一轴触边与场同向增减，第二轴反向。只改变有限个 $a_i$ 时，整张 $c$ 表的律仍只变有界倍。最后读数用均匀单位号场，符合[固定盒负幂](../bypass/block.md)的假设。

取固定 $z$ 使 $\epsilon_1 z>D_1+2$，对足够大的固定小盒 $U$ 设
$$
       M_U=|U|^{-1}\sum_{i\in U} r_i m_i(c,h),\qquad
       H(a)=\mathbf1_{\{\max_{i\in U}\sqrt{a_i}
                   \langle\cos\theta_i\rangle_{a,v_0/4,h}\ge h^\eta\}} .
$$
$H$ 递增，$\eta>0$ 留待选取。对 $t\in[v/2,v]$，记 $Z_t=\lambda[H\nu_{a,t,h}(M_U^{-z})]$。若 $H=1$，选达到最大值的 $o$。在 $t=v_0/4$ 按条件角律对 $r_o$ 乘场为 $h c_i$ 的符号均值求期望，正是此处 $\sqrt{a_o}\langle\cos\theta_o\rangle$。于是由[角内正负矩 (1)](../enhancement/sector.md#结论)，对某个仅依赖固定参数的 $d>0$，
$$
                   \nu_{a,t,h}[(r_o m_o(c,h))^{-d}]\le h^{-\eta}.
                                                                      \tag{3}
$$
使用正负矩时两端都先取场 $h c_i$，正侧的 $d$ 次矩至少是一次矩，乘确定的 $\sqrt{a_o}$ 在乘积中抵消。最后增到单位号场。

为清楚起见，列出[低磁化倾斜](../enhancement/sign.md#先在固定小盒上排除联合低尾)的收尾。若 $Z_v\ge h^{-1}$，则全段 $h^{-1}\le Z_t\le C h^{-z}$。给定 $a$，按 $M_U^{-z}$ 重权 $\nu_{a,t,h}$ 为低表，高表为原来的 $\nu_{a,t,h}$。两表共用按 $H\nu_{a,t,h}(M_U^{-z})$ 另加权的 $a$。由上述改动费用，对 $t$ 积分后可选一点及一份保序耦合，以至少 $3/4$ 的概率有
$$
        \sum_{i,j:\,|i-j|_1\le1}
            \mathbf1_{\{b_i^+\ne b_i^-\}}
                             (1-\log(a_j b_j^-))^2\le C\log(1/h).
$$
低侧 $M_U>h^{1/(2z)}$ 的概率至多 $h^{1/2}$。故在重叠部分，由单点 $m_i^-\le C r_i^-+h$ 得 $m_o^-\le C_U h^{1/(4z)}$，由[反向水平带 (2)](../enhancement/band.md#从很低到不很高)得 $m_o^+\le h^{c_*}$，$c_*>0$ 不读 $\eta$。现在固定 $\eta<c_* d/2$，就与 (3) 矛盾。故 $Z_v<h^{-1}$。按 Markov，在 $H=1$ 上本小盒的低尾至多 $h^{\epsilon_1 z-1}$。取有限个相同小盒覆盖[角图小场下尾](point.md#结论)给出的较大固定盒，使用 $v_0/4$ 和例外指数 $D_1+1$，即得 (2)。

## 零场表上的比较

任选目标参数 $v>0$，令 $w$ 在 $[v/2,v]$ 独立均匀取样。在每一份 $a,w$ 上，耦合
$$
       c'\sim\nu_{a,w,h},\qquad c\sim\nu_{a,w,0},\qquad c'\ge c .
$$
由条件格条件及场的配分比递增即可。平移平均后，给定周期体积 $V$，用增压在 $[0,hV]$ 及关于 $w$ 的导数，有
$$
             \mathbb E[(r_i'-r_i)^2]
                \le\mathbb E[(c_i')^2-c_i^2]\le 2h/v .
$$
把两表符号边强之差桥接成非负辅助场 $H_i'$，由[两表桥 (1)](../enhancement/bridge.md#路上的下界)及 Jensen，可在低表上用场 $h+H_i'$ 使单位号均值不小于 $m_i(c',h)$，且 $\mathbb E H_i'\le C_v h^{1/4}$。此处原始场已是同一单位号场，只需将各普通边差 $d_e$ 换成沿边两条 $\operatorname{arctanh}\sqrt{\tanh d_e}$ 的边，再把中间符号钉正。

令 $h'\ge h$，用场 $h'+H_i'$ 代替 $h+H_i'$，再扣去 $H'$。由 Ising 的 GHS，均值下降至多
$$
             \sum_j H_j'\operatorname{Cov}_{c,h'}(\sigma_i,\sigma_j).
$$
按 $i$ 取平均，再用平移不变性。固定表及 $j$，该协方差按 $i$ 求和至多 $m_j(c,h')/h'\le1/h'$，仍由 GHS。因此
$$
       \mathbb E[r_i'm_i(c',h)-r_i m_i(c,h')]_+
                 \le C_v(\sqrt h+h^{1/4}/h').                       \tag{4}
$$
没有要求辅助场和磁化率独立。

取 $h=(h')^b$，$b/4-1>D+\epsilon+2$。用 (2) 于 $\epsilon_1=\epsilon/(2b)$ 及 $D_1=D+1$，得到固定空间盒。对盒内各点用 (4) 及 Markov，得到 (1) 所需的失败率。最后用 $w\le v$ 及 $c$ 律的随机单调性去掉 $w$ 的平均，即得结论。
