# 固定一个 FK 块以后逐点翻号的次序

**研究推导，待复核。** [耗尽边副本](exhaust.md)的正终点分解可在一张固定的 FK 开边表上逐项完成。给块选一个根以后，存在经过块中每个点一次的随机次序。沿此顺序把整个负块逐点改为正块。每到一枚指定点，翻到此前的点集可由另一张随机划分的独立公平号给出。顺序与划分的对应只对单个截点使用。

在三维纯牛顿平台上，按两枚普通磁腿取根和截点。先、后两段磁测度的交量必须给出普通布朗桥占用。这里的两段来自**同一个**磁团簇。

## 一份给定的开边表

任意有限零场铁磁 Ising 图，耦合 $K_e\ge0$。先验中各点符号 $\sigma_i$ 独立等概，边权为 $e^{K_e\sigma_u\sigma_v}$，$e=uv$。给定开边集 $\omega$ 的未归一密度是
$$
    W_\omega(\sigma)=\prod_{e\notin\omega} e^{-K_e}
               \prod_{e\in\omega}(e^{K_e\sigma_u\sigma_v}-e^{-K_e}).
$$
因此有正权的符号表恰是在每个开块上常值的表，权为同一个 $W_\omega^0$。以下只看 $W_\omega^0>0$。

固定根 $i$，其所在块记为 $C$。使用[耗尽的步列积分](exhaust.md#两次搬运的余边) $\nu_{ij}$，边权已包含绝对值，即该页 $J_{uv}r_ur_v=K_e$。令 $E_\gamma$ 为步列中用过至少一次的边集。写 $p$ 为走毕的削弱量，特别地 $p_j=0$。

定义
$$
 \begin{aligned}
    Q_{ij,\omega}(\sigma)
       &=\int\mathbf1_{\{E_\gamma\subseteq\omega\}}
                \prod_{e\notin\omega}e^{-K_e}
                \prod_{e\in E_\gamma}e^{K_e p_up_v\sigma_u\sigma_v}\\
       &\hspace{2em}\cdot
                \prod_{e\in\omega\setminus E_\gamma}
                 \big(e^{K_e p_up_v\sigma_u\sigma_v}-e^{-K_e}\big)
                       \,d\nu_{ij} .
 \end{aligned}                                                       \tag{1}
$$
它非负，不看 $\sigma_j$，且 $j\notin C$ 时为零。还有
$$
   \boxed{\qquad
         \sum_j \sigma_j Q_{ij,\omega}(\sigma)
                              =\sigma_i W_\omega(\sigma) .
           \qquad}                                                  \tag{2}
$$
事实上对任意边集 $S$，将左侧先对 $\omega\subseteq S$ 求和。未使用的 $S$ 内边两项相加都返回削弱后的指数，而步列限于 $S$。按[符号分解 (2)](exhaust.md#终点的正性)，总和恰为
$$
        \sigma_i\prod_{e\notin S}e^{-K_e}
                             \prod_{e\in S}e^{K_e\sigma_u\sigma_v}.
$$
这也是 (2) 右侧对同一批 $\omega$ 的和，故逐集反演得证。取 $S$ 为全部边还说明
$$
                 \sum_\omega Q_{ij,\omega}(\sigma)
                          =e^{\sum_e K_e\sigma_u\sigma_v} M_{ij}(\sigma)
                                                                    \tag{3}
$$
正是原来的逐对终点分解。

## 一个次序的每个截点

固定 $C$ 外每个开块的符号，不要求各块同号。(1) 的值与这些选择无关。在 $C$ 上符号表的有向立方体中，每条边把一个 $\sigma_j$ 从负改正，放上流量 $Q_{ij,\omega}/W_\omega^0$。由 (2)，流入减流出在全负表为 $-1$，在全正表为 $1$，在其余处为零。沿正向无圈，所以它是从全负到全正的单位流。每次按出流比例选取下一点，就得到 $C$ 上的一个随机全序 $\prec$。其每步的经过概率等于所放的流量，按正号个数逐层归纳即可。

因此对每个 $j\in C$，从全序取
$$
       \sigma^{[j]}_u=\begin{cases}
              +1,&u\prec j,\\
              -1,&j\prec u
                           \end{cases}\qquad(u\ne j,\ u\in C)
$$
并在 $j$ 处另取独立等概符号，所得表在每份配置上的概率恰为 $Q_{ij,\omega}/(2W_\omega^0)$。若 $C$ 外的开块也给独立公平号，则整份表的概率为 $Q_{ij,\omega}$ 除以 $\sum_\sigma W_\omega(\sigma)$。这说明对原 FK 图再平均时，按 $j\in C_i$ 取权的中间态恰有 (3) 的密度。翻号顺序的抽取不需要预先指定 $j$。

对这个截点再看 (1) 的积分。每条开边上的因子都可写为 $b_e+c_e\mathbf1_{\{\sigma_u=\sigma_v\}}$，$b_e,c_e\ge0$，且接到 $j$ 的边都有 $c_e=0$。按非负项展开，得到一份子边集上的随机连通划分 $\mathcal P_j$。给定划分后各块符号独立等概，$j$ 是单点块。因此可以在抽取全序与该截点符号以后，按条件概率再补抽 $\mathcal P_j$。没有把不同截点下的划分说成同一张表。

## 截点秩与块质量

给定 $\omega,i$，任取 $C$ 上的概率 $p$，在全序以外独立地按 $p$ 选 $j$。取 $\mathcal P_j$ 的各块 $D\subseteq C$。则
$$
      \boxed{\quad
        \mathbb E\sum_{D\in\mathcal P_j,\ D\subseteq C}p(D)^2
                              =\frac13+\frac23\sum_{j\in C}p_j^3 .
             \quad}                                                 \tag{4}
$$
确实，给定次序时，让 $j$ 处的质量在负号和正号间连续划过，则 $\sum_{u\prec j}p_u+t p_j$ 在 $j\sim p$ 及 $t$ 为独立 $[0,1]$ 均匀数下服从 $[0,1]$ 均匀律。故对应的带号和在 $[-1,1]$ 均匀。把 $2t-1$ 换成公平号，二次矩增加 $2p_j^2/3$。用划分后的独立符号计算二次矩即得 (4)。

更一般，对任意奇数个互异点组成的 $A\subseteq C$，
$$
            \sum_{j\in A}
                \Pr\{A\setminus\{j\}\text{ 在 }\mathcal P_j
                                  \text{ 的每块中均占偶数点}\}=1 .     \tag{5}
$$
因各项恰为截点符号在 $A\setminus\{j\}$ 上的乘积均值，在每份次序上求和就是从正一开始的奇数项交错和。

## 普通磁端取样

下面取[普通终点比较 (1)](ending.md#两种走法)的三维球面图，另取 W 及纯牛顿平台。$Y$ 为所用轴，$f,g$ 是固定非零非负光滑紧支的普通磁窗母函数。先按真实 $Y$ 绝对值 $r_i$ 开 FK 边，耦合 $K_{uv}=J_{uv}r_u r_v$，其余轴可保留真实自旋。用
$$
             [f]_i[g]_j r_i r_j\mathbf1_{\{j\in C_i\}}
$$
取有序的根 $i$ 和截点 $j$，按两位置求和，最后除以总质量 $\mathbb E\,Y([f])Y([g])\to G(f,g)$。在 $C=C_i$ 内使用上述次序与中间态。记
$$
    Y^0_R(h)=\sum_u [h]_u r_u\sigma^{[j]}_u,\qquad
       D_R^Y=\frac1{\alpha m_R}\sum_u(r_u^2-1/N)\delta_{u/R},
            \quad \alpha=1/\sqrt2 .
$$
其它真实轴的磁场记为 $\Phi_R^{\rm ext}$。则

$$
 \boxed{\quad
       (Y^0_R,\Phi_R^{\rm ext},D_R^Y)
        \ \Longrightarrow\
       \left(\Phi_Y,\Phi^{\rm ext},
               (1-1/N)(P_Y+L)-\frac1N\sum_{b\ne Y} P_b\right).
      \quad}                                                       \tag{6}
$$
这里 $P_b={:\Phi_b^2:}/2$，所有 $\Phi_b$ 都是相互独立的牛顿高斯场。$L$ 为[参考桥占用](fraction.md#连续场上的三个根)，端窗 $f,g$，已除去 $\alpha$，与整套高斯场独立。两枚宏观端点也可一并记录，用与 $L$ 相同的桥。

为证，对 $Y^0_R$ 取任意固定次磁矩，可另乘其余两份读数的任意有界筛选。奇数次为零。对偶数次，由 (3) 及 $r_i r_j M_{ij}=Y_iY_j c_i^{\delta_j}$，先展开 $Y$ 的符号，得到以 $i$ 出发、在 $j$ 耗尽的限制。由[终点比较](ending.md#两种走法)，换成第一条配对路终点在 $j$，绝对误差趋零。此时可直接指定连接所选的 $i,j$ 两腿，因为外腿的重合质量趋零。确实任选两腿重合时，非负包络的词中用该点平方至多一，两个格点权相乘求和仅付 $O(1/(R^3g_R))$，其余固定阶磁矩有界。两端位置测试先对窗的乘积使用，再一致逼近即可。

沿真实 $Y$ 轴读这条配对路，扣去实际时间 $T$ 后在余图取磁矩。这里不更换路径的颜色。其它实轴不变，$r_u^2$ 等于余图 $Y$ 的实际平方加 $T_u$。未接入第一条路的各个 $Y$ 腿在余图上读，因它们各自属于余下的配对。此分解可直接用[逐对的 Dirichlet 分配](../reconnect/join.md#给定路径后仍有一份余图开边)。所用筛选只读 $Y$ 轴以外的坐标和 $r^2$，故也不变。于是 $D_R^Y$ 是余图的无迹张量，再加 $(1-1/N)T/(\alpha m_R)$ 的相应读数。按[余图磁场及真实占用](../saturation/shift.md#保留全部余图磁场后的低阶时间)与[无迹张量](../thickness/square.md#指定桥以后的无迹张量)，这给出 (6) 的全部混合测试。固定阶的中间态磁矩以不加终点限制时的正磁展开控制，故上述收敛可以保留磁矩。用磁高斯律的矩确定性即可得到联合弱收敛。

## 同一块两段的交量

令 $\mu_R^-,\mu_R^+$ 为 $C$ 上已经翻过和仍为负号的两份正磁测度，即把 $r_u[h]_u$ 分别放进相应的一侧。$j$ 处用独立公平号决定归属。$C$ 外的磁场记为 $B_R$，整块取正号或负号时的磁场为 $Y_R^+,Y_R^-$。则
$$
          Y_R^0=B_R+\mu_R^--\mu_R^+,\qquad
        Y_R^\pm=B_R\pm(\mu_R^-+\mu_R^+).
$$

这些变量都有共同子列极限。事实上磁块质量的固定阶矩由[独立符号](../reconnect/sign.md#两轴的独立符号)的磁矩控制。按选块权取样并强制整块同一指定号后，关于原来真实开边及磁场联合律的密度至多
$$
        \frac{2\sum_c u_c(f)u_c(g)}{\mathbb E\, Y([f])Y([g])},
                   \qquad u_c(h)=\sum_{u\in c}[h]_u r_u .
$$
该密度有所有固定阶矩界，因分子是磁乘积的条件均值乘二。这也给出传递联合紧性所需的界。

在任一共同极限中省略 $R$，对固定光滑紧支的实测试 $v$，用非负光滑紧支近似单位 $\eta_l$ 作卷积并以 $l$ 为下标。则
$$
       \boxed{\qquad
            2\int v(x)\,\mu^-_l(x)\mu^+_l(x)\,dx
                               \ \longrightarrow\ L(v)
                                \quad\text{依概率。}
              \qquad}                                                \tag{7}
$$
$L$ 在此样本中按 (6) 右侧等式由 $D^Y$ 和中间态磁场确定。

确实，对于 $Y^\pm$，由密度矩和原图[无余项的张量律](../frequency/residual.md#等式)，用各自的 $Y^\pm$ 构造的 $P^\pm$ 都满足
$$
              D^Y=(1-1/N)P^\pm-\frac1N\sum_{b\ne Y}P_b .
$$

这些 Wick 平方仍扣同一原高斯方差，平滑中心化后按二阶均方或依概率取限即可。因而
$(P^++P^-)/2-P_Y=L$。在固定平滑度时，左侧的读数是
$$
          2\int v\mu_l^-\mu_l^+
                         -\int v B_l(\mu_l^--\mu_l^+).
$$
后一项趋零。事实上在格点先只对 $C$ 外各块的独立符号取二阶平均，它至多给出
$$
           \sum_{d\ne C}\left(\int h(u_C)_l(u_d)_l\right)^2 ,
$$
其中 $h\ge|v|$ 为光滑正包络。乘选块权并对 $C$ 求和，上界为最大选块权乘以对所有不同块的平方和。最大权的各固定阶矩一致有界，平方和由[同色分离 (1)](../reconnect/sign.md#两轴的独立符号)在先格距再去平滑下趋零，故先限制最大权为有界就够。取格距极限时固定 $l$ 可用平滑读数的连续性。最后撤去最大权限制并送 $l\downarrow0$，得 (7)。

这里没有证明两段正磁测度在空间上分离，也没有将一个截点的桥律提升到多个截点的联合桥律。
