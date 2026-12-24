# 四分量磁化率发散点的任意弱易轴有序

研究推导，待复核。取三维最近邻 $N=4$。在各向同性参数 $\beta$ 上，记 $m_X(\beta,\beta,s)$ 为增加齐次单点项 $sX_i^2$ 后的最大平移不变纵向磁化，等于纵场压强在零点的右导数。则
$$
          \boxed{\qquad
           \beta\in\mathcal D_4
                   \quad\Longrightarrow\quad
                  m_X(\beta,\beta,s)>0\qquad(s>0).
             \qquad}                                                \tag{1}
$$
由[纵横响应的传递](../anisotropy/response.md#传递单点易轴)，也得到任意弱单轴增键或横向减键即有序。纯单点易轴配合[有限磁化率处的稳定性](stable.md)，给出 $\mathcal D_4$ 的另一刻画。这里不假设 $\mathcal D_4$ 是区间，尚未证明各向同性上两个阈值重合。

证明中先按**无场**半径律取环境，再在活动平面上单独加场。早先[单轴振幅](axis.md)的证明需要另一块的两键符号。这里仅用两个圆周，另用[磁化水平带](band.md)及[条件磁化上尾](sprinkle.md)防止少数半径表承担全部微分。

## 假设存在易轴无序区

设 $\beta\in\mathcal D_4$。沿用[两块圆周](four-arm.md)的模型
$$
    \sum_{ij}\left[\beta(X_iX_j+Y_iY_j)
              +(\beta-q)(Z_iZ_j+W_iW_j)\right]+s\sum_i X_i^2 .        \tag{2}
$$
先取 $q=0$。非负纵场下每个 $X$ 均值随 $s$ 增加，因为给定活动平面的半径平方 $a_i=X_i^2+Y_i^2$ 后，条件均值及配分的 $s$ 对数导数都随 $a$ 增加，半径律有 FKG。由场积分及压强右导数，相同单调性传至最大纵向磁化。这也处理了原模型已有序的情形。

反设原模型 $m_*=0$，且存在 $s_*>0$ 使 $q=0,\ 0<s<s_*$ 均无纵向磁化。则存在 $b>0$，使 $0\le q\le b,\ 0\le s\le b$ 的 (2) 也没有纵向磁化。说明这一传递。在环面上，固定纵场 $0\le h\le1$。将 $Y$ 的键强也从 $\beta$ 降至 $\beta-q$ 只使纵向均值增加。确实改用 $XZ$ 和 $YW$ 两块，第一块 $X$ 键较强，第二块 $Y$ 键较强，两个角的作用均为非负系数余弦和。给定第一块半径平方后，$X$ 均值递增，$Y_iY_j$ 均值递减，故协方差非正。再按[横向减键的上界 (1)](../anisotropy/transverse.md#用一次横向旋转消去半径端点损失)，把三根横轴同时升回 $\beta$，同时把 $s$ 增为 $s+Cq$，均值也不减。取 $b$ 充分小，使 $s+Cq<s_*$，对场积分再用压强割线即得所述矩形。以下固定这样的 $b$，必要时减小使 $b<\beta/2$。

在偶环面 $\Lambda$ 上记 $\lambda_{s,q}$ 为 (2) 的半径平方律，取场为零。给定 $a$ 后，活动角的作用另取为
$$
  \beta\sum_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
       +s\sum_i a_i\cos^2\theta_i +h\sum_i\sqrt{a_i}\cos\theta_i .
$$
用 $\langle\cdot\rangle_{a,s,h}$ 表示这一个圆周上的读数，记
$$
     g_x(a;s,h)=\langle X_x\rangle_{a,s,h},\quad
     m_x(a;s,h)=\langle\cos\theta_x\rangle_{a,s,h},\qquad
     M_\Lambda(s,q,h)=\lambda_{s,q}g_x(a;s,h) .
$$
这样 $M_\Lambda$ 与 $x$ 无关，且关于 $s,q,h$ 都不减。下文不对 $\lambda_{s,q}$ 加场。

## 一组局部代价

仍先给定 $a$。设 $r_i=\sqrt{a_i}$，$c_i=|\cos\theta_i|$，$X_i=r_i c_i\sigma_i$。给符号 Ising 作带鬼点 $\partial$ 的 FK 表示，普通键强为 $\beta r_i r_j c_i c_j$，场边强为 $h r_i c_i$。设
$$
     f_x=r_x c_x\mathbf1_{\{x\leftrightarrow\partial\}},\qquad
     D_{xi}(a;s,h)=\operatorname{Cov}_{a,s,h}(f_x,c_i^2)
                =\operatorname{Cov}_{a,s,h}(X_x,\cos^2\theta_i).
$$
第一式在 $c$ 与 FK 图的联合律上计算，第二式用给定开边后各有限簇的独立公平符号。$D_{xi}\ge0$。有
$$
        \partial_s g_x=\sum_i a_i D_{xi},\qquad
        \sum_x D_{xi}=\partial_h\langle c_i^2\rangle_{a,s,h}.
                                                                    \tag{3}
$$

[连续振幅揭示及单边比较 (3)、(5)](axis.md#有限图和揭示不等式)适用于此条件图。具体地，若按合法次序决定普通开边上的一个递增事件 $A$，只在两端 $c$ 均已读后读普通边，不读场边，记 $\delta_i,\delta_e$ 为揭示概率。则
$$
 \begin{aligned}
 \operatorname{Cov}_{a,s,h}(f_x,\mathbf1_A)
     &\le C\sum_i \delta_i D_{xi}
             +C\sum_{e=ij}\delta_e(D_{xi}+D_{xj}),\\
 \operatorname{Cov}_{a,s,h}(f_x,\omega_{ij})
     &\le C(D_{xi}+D_{xj}) \qquad (ij\text{ 普通边}).
 \end{aligned}                                                       \tag{4}
$$
此处 $C$ 不依赖任何 $r_i$ 的正下界。第一式使用协方差版本。在所引随机数替换证明中，首份样本上 $\mathbf1_A$ 与实际样本相同，末份样本与实际独立，故将首末 $f_x$ 差乘实际 $\mathbf1_A$ 后取均值就是所需协方差。仍可按各步 $f_x$ 的绝对差上估，至多多出因子二。场边可以连到同一个固定振幅一的鬼点，未读的场边始终在剩余 Ising 配分内，另一个符号配分仍对数超模。单点条件密度一致可比，因为每个普通点度数有界。

为核对第二式的常数，对底强度 $J=\beta r_i r_j$，给定 $c$ 时 FK 开启权 $v=e^{2J c_i c_j}-1$ 的对数导数为 $2J c_j/(1-e^{-2J c_i c_j})\ge1/c_i$。将 $c_i$ 调到其一半时，所有非零的 $v$ 之比在固定正紧区间，与 $J$ 下界无关。故所引证明中给定振幅的协方差仍受局部减半之差控制。对于条件均值
$$
      p_{ij}=\tfrac12(1-e^{-2J c_i c_j})
                                   (1+\langle\sigma_i\sigma_j\rangle_c)
$$
的比较，该证明先给定 $c_i,c_j$ 两个端点，所以只需在 $k\ne i,j$ 时用配分对数混合导数中的 $J\partial_{c_k}(c_j\langle\sigma_i\sigma_j\rangle_c)$。此时 $p_{ij}$ 的相应导数也有 $J c_j$ 因子。两端的条件均值比较则只用 $p_{ij}\in[0,1]$。其余按半段积分、条件 FKG 及阈值分解即可。零半径是零测集。

最后对每一个 $D_{xi}$ 有
$$
               \lambda_{s,q}D_{xi}
                   \le C \lambda_{s,q}(a_i D_{xi}).                 \tag{5}
$$
事实上去掉 $\sqrt{a_x}$ 后，$D_{xi}$ 是两个余弦和的协方差。乘活动角配分平方后，它对各处半径有非负幂级数，见[双角展开](band.md#删去一个水平带的代价)。升高 $a_i$ 使配分至多增大固定倍数，显式的 $\sqrt{a_x}$ 也不减。因此在给定所有其它半径后，$a_i<1/2$ 的部分由 $a_i\ge1/2$ 的部分控制。这里用了 $\lambda_{s,q}$ 的单坐标条件密度上下界。由 (3)、(5) 和半径 FKG，
$$
                      \sum_i\lambda_{s,q}D_{xi}
                             \le C\partial_s M_\Lambda(s,q,h).
                                                                    \tag{6}
$$
右侧多出的项是 $g_x$ 与半径密度中活动角配分的 $s$ 对数导数的协方差，非负。

## 冻结环境后另加场的上界

对每个 $0\le s<b$、$0\le q\le b$，有
$$
        \limsup_\Lambda M_\Lambda(s,q,h)
                        \le C_s h^{1/80000}\qquad (0<h\le1).        \tag{7}
$$
常数在 $s$ 离 $b$ 有固定距离时统一。给定 $a$，以 $p_e(h)$ 表示普通边 $e=ij$ 的开启概率。增加 $h$ 后，$c$ 与开边的联合律随机增加，由符号 Ising 的 Griffiths 和条件 FK 单调性即得。普通边在给定自旋时的开启概率不随 $h$ 显式变化。因此
$$
  \partial_h p_e(h)=\sum_x\operatorname{Cov}_{a,s,h}(\omega_e,f_x)
                  \le C\sum_x(D_{xi}+D_{xj}) .
$$
确实按自旋微分以后给定全部开闭边和 $c$，普通边事件已知，$X_x$ 的条件均值正是 $f_x$。

记 $Q_i(a;s,h)=\langle X_i^2\rangle_{a,s,h}$，此处含 $a_i$ 因子。用 $\lambda_{s,q}$ 平均，按 $h$ 从零积分，用 (3)、(5) 得
$$
     \lambda_{s,q}(p_e(h)-p_e(0))
          \le C\sum_{k=i,j}\lambda_{s,q}(Q_k(a;s,h)-Q_k(a;s,0)).
$$
记 (2) 原模型上齐次纵场为 $h$ 的单位体积对数配分为 $P_\Lambda(s,q,h)$。该场下半径律随机支配 $\lambda_{s,q}$，因为场改动的对数密度比由沿场积分 $g_x$ 求和给出，随 $a$ 递增。$Q_k(a;s,h)$ 也随 $a$ 递增。故平移不变性给
$$
 \lambda_{s,q}(Q_k(a;s,h)-Q_k(a;s,0))
        \le \partial_s[P_\Lambda(s,q,h)-P_\Lambda(s,q,0)].
$$
对 $s$ 的任意子区间积分至多为 $h$。这一步虽用到了真场下半径律，所估计的仍是同一份零场半径律内两种角图的差。

在条件角图中，若原点接到鬼点，则或者只经普通边已达 $\partial Q_n$，或者 $Q_n$ 中至少有一条场边开启。每条场边开启概率至多 $2h$。普通开边的一臂在增场后的概率增量，由有序耦合至多为 $Q_n$ 中各 $p_e$ 增量之和。因此对 $s<s'<b$，
$$
 \begin{aligned}
    (s'-s) M_\Lambda(s,q,h)
       &\le \int_s^{s'}M_\Lambda(t,q,h)\,dt\\
       &\le C n^3 h+
              \int_s^{s'}\Pr_{t,q,\Lambda}(0\leftrightarrow\partial Q_n)\,dt .
 \end{aligned}
$$
末项是 (2) 在零场的普通开边。取环面上极限，使用[易轴一臂 (2)](four-arm.md#一臂)及有界性，再取 $s'=(s+b)/2,\ n=\lceil h^{-1/4}\rceil$，即得 (7)。

## 同一读数的下界

有
$$
         \liminf_\Lambda M_\Lambda(0,0,h)\ge c\sqrt h
                                      \qquad(0<h\le1).               \tag{8}
$$
取 $l=\lceil h^{-1/2}\rceil$，$B=Q_l$，$S_B=\sum_{i\in B}X_i$。在原始零场各向同性环面模型上，$V=\mathbb E S_B^2\ge c l^4$，对固定 $l$ 和充分大环面成立。事实上全格按原假设有[盒和下界](../axis/block.md#沿所有半径)，$B$ 的内半盒即可给所列界，环面趋于唯一平移不变态。由 Lee–Yang 乘积，$\mathbb E S_B^4\le3V^2$。记 $T=\mathbb E[S_B^2\mid a]$，由条件 Jensen 及二阶矩界，$\lambda_{0,0}(T\ge V/2)\ge1/12$。

在同一份条件角图上，先把场限于 $B$，再用压强割线，得
$$
  \sum_{i\in B} g_i(a;0,h)
      \ge h^{-1}\log\langle e^{h S_B}\rangle_{a,0,0}
      \ge h^{-1}\log(1+h^2 T/2).
$$
首步还用了 Ginibre。对 $a$ 平均并除以 $|B|$ 即得 (8)。由单调性，对所有 $s,q\ge0$ 也有相同下界。

## 独立标记决定的事件

固定 $a$，仍在条件角图上取场 $h$。各点独立以概率 $p\in(0,1/2)$ 作标记，独立于一切自旋和开边。记 $\mathcal C_i$ 为 $i$ 处只用普通开边的簇，$A_i$ 是这个簇中有标记的事件，$\theta_i=\Pr_{a,s,h}(A_i)$ 包括标记平均。证明
$$
     \theta_i\le C[p+m_i(a;s,h+p)],\qquad
          \langle f_x\mathbf1_{A_x^c}\rangle_{a,s,h}\le C h/p.        \tag{9}
$$
这里第二式也平均标记。给定 $c$ 和普通开闭边，簇 $D$ 接到鬼点的概率为
$\tanh(h\sum_{j\in D}r_j c_j)$。这可按簇号的权 $e^{\pm h\sum r_j c_j}$ 及给定符号后的场边开启率直接计算。所以该概率乘 $(1-p)^{|D|}$ 至多 $h|D| e^{-p|D|}$，得到第二式。

另有统一于 $a$ 的
$$
     \Pr_{a,s,h}\left(|\mathcal C_i|=k,\
             \sum_{j\in\mathcal C_i} r_j c_j<\alpha k\right)
                     \le C e^{-k}\qquad(k\ge1)                      \tag{10}
$$
其中 $\alpha>0$ 足够小。给定自旋，含 $i$ 的任一指定 $k$ 点树全部边打开的概率至多为
$(2\beta)^{k-1}\prod_{j\ne i}r_j c_j$，乘积只取树顶点，沿每条树边保留子端的振幅。若该树顶点的振幅和小于 $\alpha k$，则 $k\ge2$ 时乘积至多 $(2\alpha)^{k-1}$。以 $i$ 为根的每棵树可由一条长 $2(k-1)$ 格步列遍历，故树数至多 $6^{2(k-1)}$。任一合格簇有这样的生成树，得到 (10)。

在 (10) 所计部分，$\theta_i$ 的贡献至多 $C p$。余下用
$$
    1-(1-p)^k\le\min(1,pk)\le
           C_\alpha\tanh\left((h+p)\sum_{j\in\mathcal C_i}r_j c_j\right).
$$
右侧随 $c$ 和普通开边增加。故还可将抽样场提高到 $h+p$，其均值即该场下的符号均值乘 $C_\alpha$。给定 $c$ 的符号均值非负递增，$c_i$ 的均值一致离零，故用 FKG 可把符号均值上估成 $C m_i(a;s,h+p)$。注意这里是单位角的一次谐波，并不除以 $r_i$。这就证得 (9)。

为决定 $A_x$，固定整份标记，向外探索每个带标记的普通簇。读取普通边前先读取两端 $c$。不需读取场边。某个 $c_i$ 被读要求 $i$ 或某个邻点属于一个被探索的簇，边被读要求其中一端属于这种簇。于是先用 (4) 再平均标记，结合 (9) 得
$$
 g_x(a;s,h)\le C h/p+g_x(a;s,h)\theta_x+
               C\sum_i\left(\theta_i+\sum_{j\sim i}\theta_j\right)
                                          D_{xi}(a;s,h).             \tag{11}
$$
标记本身不付协方差项，因为 $f_x$ 与标记独立。此处不能直接把 $\theta_j D_{xi}$ 的两因子分别对半径平均。

## 在场的小区间上去掉少数大值

固定 $0<t_1<t_2<b$，取 $0<\delta<b-t_2$。以下用 $q=0$。令 $0<l\ll1$，$p=l^{1/3}$。对 $t_1\le s\le t_2$ 及任意位置 $j$，由条件读数关于单点项的单调性和 (7)，
$$
 \lambda_{s+\delta,\delta}g_j(a;s,2l+p)
          \le M_\Lambda(t_2+\delta,\delta,2l+p)
          \le l^{1/300000}
$$
在 $l$ 充分小且环面随后充分大时成立。用[任意幂上尾 (1)](sprinkle.md#结论)，取 $R=l^{-1/300000}$ 及 $B=1200000$。于是存在固定 $0<\epsilon<1/3$ 和坏事件
$$
 E_j=\{m_j(a;s,2l+p)\ge l^\epsilon\},
                      \qquad \lambda_{s,0}(E_j)\le l^4              \tag{12}
$$
对上述 $s$ 一致。标记估计给 $\theta_j\le C l^\epsilon+\mathbf1_{E_j}$，对 $l\le h\le2l$ 一致。

对 (11) 在 $x$ 平均、对 $\lambda_{s,0}$ 平均，并在 $[l,2l]$ 积分。写
$$
              U_\Lambda(s)=\int_l^{2l}M_\Lambda(s,0,h)\,dh .
$$
不含坏事件的项用 (6)，含坏事件的末项则先对 $x$ 求和，使用 (3) 的第二式。具体地，固定 $i,j$ 时
$$
  \lambda_{s,0}\left[\mathbf1_{E_j}
                   \int_l^{2l}\sum_x D_{xi}(a;s,h)\,dh\right]
        \le \lambda_{s,0}(E_j)\le l^4 ,
$$
因为 $E_j$ 与正在积分的场无关，且条件二次矩至多为一。由于度数有界，除以体积后合计仍至多 $C l^4$。故
$$
          U_\Lambda(s)\le C l^{5/3}+ C l^4+
                       C l^\epsilon[U_\Lambda(s)+U_\Lambda'(s)] .
$$
由 (8) 及单调性，$U_\Lambda(s)\ge c l^{3/2}$，对每个固定小 $l$ 取充分大环面时成立。吸收右侧前三项后得
$$
                \partial_s\log U_\Lambda(s)\ge c' l^{-\epsilon},
                                   \qquad t_1\le s\le t_2 .
$$
这不可能，因为 $c l^{3/2}\le U_\Lambda(s)\le l$，故两端的对数差至多 $C(1+|\log l|)$。这排除了所设易轴无序区间，证明 (1)。
