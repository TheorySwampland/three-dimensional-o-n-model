# 按过去的半径分配热读数

研究推导，待复核。有限铁磁图，单位球面，整数 $N\ge2$，最大度及键强有界。真实场为 $h X$，$0<h\le1$。取一组有固定强度下界的匹配，编号 $i$，端点 $u_i,v_i$，在每条边强度中取一份 $\gamma_i^2$，可取全部，只需 $\gamma_i$ 有共同正下界。点积为 $E_i$。

按[高斯长度替换](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#一同时替换互不相交的边)，取 $c_0>0$ 使 $c_0\gamma_i\le1/2$。扣去匹配边的这份强度，新增标准 $N$ 维高斯 $B_i$，指数中加入
$$
       B_i\cdot[\gamma_i(s_{u_i}+s_{v_i})+c_0 h e_1] ,
$$
并将这两端的直接场改为 $(1-c_0\gamma_i)h$。积分掉全部高斯即恢复原律。令 $x_i=|B_i|^2/2$，给定全部原图自旋后，各 $x_i$ 独立，且
$$
      \mathbb E[x_i\mid s]
       =N/2+\gamma_i^2(1+E_i)+(c_0 h)^2/2+
                                   c_0 h\gamma_i(X_{u_i}+X_{v_i}).  \tag{1}
$$

## 一遍扫描

取 $0<p\le1$，$0<m\le1$。按确定顺序扫描匹配。到达 $i$ 时，以 $\mathcal H_i$ 记目前的历史。若 $\mathbb E[X_{u_i}\mid\mathcal H_i]\ge m$，抛一枚新独立的成功率 $p$ 的币，成功才读 $x_i$。否则记为待补，不抛币也不读取。扫描后按确定顺序读全部待补半径。设 $D_i$ 为被记为待补的事件。则任意实表 $t_i$ 满足
$$
 \boxed{\quad
    \operatorname{Var}\sum_i t_i x_i
        \le C\sum_i t_i^2\left[\frac1{p m^2}
                            +h^{-2/3}\Pr(D_i)\right].
      \quad}                                                       \tag{2}
$$
这允许一次扫描中用一批极稀的真实高斯长度预测磁化。其它额外信息不能加入历史。
## 任意顺序的分部

所有操作之后再读抛币失败的 $x_i$。以下次序指各半径**实际读取**的次序。对在自己读取之前的历史有界可测、在 $x_i$ 中光滑紧支的 $w_i$，用[高维径向分部](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)和[顺序分部](../center/triangular.md#顺序分部)。具体地，用 $\rho$ 表示全表 $x$ 的密度，$m_j,M_{jk}$ 为给定全部 $x$ 后的纵向均值、同号两点，包含实际半径。置
$$
       q_i=c_0 h w_i,\qquad g^i_i=\partial_i w_i-w_i,\qquad
      g^i_{u_i}=g^i_{v_i}=\gamma_i w_i,\qquad
      R_i=-q_i-m^{\mathsf T} g^i=-\rho^{-1}\partial_i(\rho m_i w_i).
$$
这里 $g^i$ 的其它元为零，$m$ 在矩阵式中表示整个均值向量。可以用在 $x_i=0$ 处光滑的测试。记 $g=\sum_i g^i$。有
$$
 \begin{aligned}
    \mathbb E(\sum_i R_i)^2
      &=\mathbb E\left[\sum_i M_{ii}(\partial_i w_i)^2+
                          g^{\mathsf T}(mm^{\mathsf T}-M)g\right]\\
      &\ge c\,\mathbb E\sum_i M_{ii}
                      [(\partial_i w_i)^2+\mathbf1_{[1,2]}(x_i) w_i^2].
 \end{aligned}                                                       \tag{3}
$$
单项是[平方公式 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#二长度变量的两次分部)仅对一个长度分部。若 $i$ 在 $j$ 以前，减掉矩阵交叉项后，剩
$$
      -q_iR_j-(g^i)^{\mathsf T}(-m q_j-Mg^j).
$$
平均为零，因为对 $j$ 用两式分部时 $q_i,g^i$ 不读 $x_j$。确实，固定独立随机数和除 $x_j$ 外的表，直至要实际读 $x_j$ 为止的一切决定都不读它。这也证明带先后顺序事件的同一计算。下界用[局部对角项](../../../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md#结论)，如[零场分部 (3)](radius.md#只给新增点加场)。

抛币处允许加入所有均值为零的币增量 $N_i=(I_i-p)c_i$，$I_i$ 为币结果，$c_i$ 是抛币前历史的有界函数。无币则取零。币增量彼此正交且与所有 $R_j$ 正交。对较早读取的 $j$ 给定全表及此前随机数平均该币，其它时候在 $x_j$ 分部。所有 $\sum R_i+\sum N_i$ 的像在联合零均值平方可积空间稠密。照[按历史倒推](../center/triangular.md#按记录决定下一个抽样)，若与像正交，先在最后实际读取的变量上取任意紧支测试，得到该函数在该变量上是常数。逐次倒推，遇到币用正交性消去币的依赖，遇到半径则积分掉未来，使用给定已读表和当前长度的 $m_i$ 正条件均值，仍得对本变量的弱导数为零。每一步是在由过去确定的分支上进行，未抛的币不进入联合空间。
## 只留下实际读过的半径

给定读 $x_i$ 之前的历史，含这一次是否入选，未读的其它高斯积分掉。在各自两端完全恢复原边和原场，已读点保留任意实际半径。去掉当前新增点 $i$ 及其两边，其两端仍有减小的直接场。以 $\langle\cdot\rangle_-$ 记所得条件图。置
$$
       H=c_0 h+\gamma_i(z_{u_i}+z_{v_i}),\qquad
       b=\langle H\rangle_-,\qquad D=\langle H^2\rangle_-,
$$
其中 $z=X+\mathrm i W$ 用任意固定横轴 $W$。由[两个条件矩](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#二两个条件矩)及[单变量积分](radius.md#一处的费用)，在这份历史下
$$
     |\mathbb E_i(m_i w_i)|^2
       \le C (b^2/D)\,\mathbb E_i
                 M_{ii}[(\partial_i w_i)^2+\mathbf1_{[1,2]}(x_i)w_i^2],
           \qquad b^2/D\le C\min\{b^{-2},h^{-2/3}\}.
                                                                    \tag{4}
$$
实际半径仅在先前新增点上无界，两端仍是单位自旋，且场均非负。特别 $D\gtrsim b^4+h b$ 不要求余图半径有界，由两端自身的二次谐波及直接项得到。

首次扫描成功时 $b\gtrsim m$。为证，给删点图补回边强 $\gamma_i^2$ 及两份 $c_0 h\gamma_i$ 场。给定除 $X$ 符号以外的数据，记 $\sigma_k$ 为该符号。补入边后在未归一分子中，插入 $X_{u_i}$ 只需估计
$$
     |X_{u_i}|\big[\langle\sigma_{u_i}\rangle+
       \tanh(\gamma_i^2|X_{u_i}X_{v_i}|)\langle\sigma_{v_i}\rangle\big],
$$
其余因子有界。两项各自非负，依次由两端原来的有符号均值乘常数控制。补回两份场只多 $O(h)$，分母改变有固定上下界。平均数据便知扫描时的均值至多 $C b$。

## 估计量

取 $Z=\sum_i t_i x_i[\mathbf1_{D_i}+\mathbf1_{D_i^c} I_i/p]$。给定全表 $x$ 对币取平均得到原测试。与 $R_j$ 配对时，先给定全表和读 $x_j$ 时的已有历史。此后还未扫描的项按币平均等于原项。已扫描项的决定不使用 $x_j$。故分部后只余
$$
        \mathbb E[Z R_j]=t_j\mathbb E\big[
              (\mathbf1_{D_j}+\mathbf1_{D_j^c}I_j/p)m_j w_j\big].
$$
对各自历史用 (4)，再用 Cauchy 与 (3)，平方费用由 (2) 右侧控制。与币增量作配对同样只需当前项，投影平方费用合计至多 $C\sum t_i^2/p$，因为给定原自旋和此前历史，当前长度二阶矩一致有界。由稠密性控制 $\operatorname{Var}Z$，再用条件 Jensen 即得 (2)。
