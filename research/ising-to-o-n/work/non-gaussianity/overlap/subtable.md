# 多个活动端中只完成任意一部分

**研究推导，待复核。** 在[续接质量相乘](meeting.md)的图上，先完成任选若干条臂。此时未完成的每一根响应，除回停下时的真幅度以后，都在一次均值趋一。于是任意子表的完整路径边缘都可按原格点总变差改为该子表自己的共表律。关键在于两个活动点的直接连接在删去一部分编号时仍可控制，再按[弱起端的反向实场](../arrival/linear.md#一根弱腿的两场亲和度)读取另一根弱腿。

## 有限图的条件

固定有限 $N\ge2$。取零场铁磁球面图列，实际半径已计入各腿。取非负窗 $F$，$G=V(F,F)$ 有一致正上下界，$\Delta=G^2-\langle X_F^4\rangle/3\to0$。$A$ 为固定有限编号集，$u_i\ge0$ 是任意起窗，$W_i=V(u_i,F)>0$ 可任意小，允许相同起窗。令 $\Pi_S$ 为 $S\subset A$ 的未归一共表桥，编号 $i$ 的端为 $(u_i,F)$，质量 $W_S$。记 $\mathbb P_S=\Pi_S/W_S$，空表质量为一。读完后剩余图为 $q_S$。在场 $t z_F+t\bar z_F$ 下记同样的量为 $W_S(t)$，$z=(X+\mathrm iY)/\sqrt2$，两根实色 $X,Y$ 用 $\sqrt2s$ 单位。配分 $P(t)$ 除以零场初值，余图配分 $P_{q_S}(t)$ 也按各自零场归一。确切地，
$$
              W_S(t)=\int \frac{P_{q_S}(t)}{P(t)}d\Pi_S .
$$
在 $S$ 中把编号 $i,j$ 直接接成 $(u_i,u_j)$，其它端不动，所得同样的带场总质量记 $H_{ij,S}(t)$。设
$$
   \boxed{\quad
        W_A>0,\qquad \sup_{t\in\{1,2,\ldots\}}\limsup
                 \max_{i\ne j\in A}\frac{H_{ij,A}(t)}{W_A}<\infty .
        \quad}                                                       \tag{1}
$$
先按每个固定场取图列上极限。$|A|\le1$ 时无第二项条件。

### 结论

对任意 $S\subset A$ 和 $i\notin S$ 有
$$
 \boxed{\begin{aligned}
     W_S/\prod_{j\in S}W_j &\to1,\\
     \mathbb E_S\left|V_{q_S}(u_i,F)/W_i-1\right| &\to0,\\
        |V_{q_S}(F,F)-G|+\sqrt{\Delta_{q_S}(F)}
                                   &\xrightarrow{\mathbb P_S}0 .
 \end{aligned}}                                                      \tag{2}
$$
首、末两行在 $S=A$ 时也成立。从 $\mathbb P_A$ 只保留 $S$ 的全部微观路资料，其分布与 $\mathbb P_S$ 相差总变差小量。也可将 $A$ 的所有臂按任一顺序读完，每条起步时先以**本张剩余表中该臂的总质量**归一。这份概率与 $\mathbb P_A$ 也相差总变差小量。后一步仍须扣除已读各臂的实际时间。

## 直接连接的费用可随编号递减

对任一固定 $t$，由[正荷源交错](interlace.md#一边沿正荷源交错)，
$$
       W_S(t)/W_S\to1,\qquad
                       P(t)\exp(-t^2 G)\to1 .                        \tag{3}
$$
确实每作一次正导数，至多少去一枚最大根参数，初表最大参数不超过 $\sqrt\Delta$。所以由[反号腿 (3)–(4)](meeting.md#反号腿与有限图比较)与 (1) 先取图列极限再送 $t\to\infty$，即得 (2) 首行。

固定 $i\in S$。由同号、异号的两个对数混合导数符号，
$$
    \frac{\sum_{j\in S\setminus\{i\}}H_{ij,S}(t)}
                         {W_{S\setminus\{i\}}(t)}
       \le
    \frac{\sum_{j\in A\setminus\{i\}}H_{ij,A}(t)}
                         {W_{A\setminus\{i\}}(t)} .                  \tag{4}
$$
具体地，左侧除以 $t$ 就是
$$
     \frac{\left\langle(\bar z_{u_i}-z_{u_i})
                      \prod_{j\in S\setminus\{i\}}z_{u_j}\right\rangle_t}
          {\left\langle\prod_{j\in S\setminus\{i\}}z_{u_j}\right\rangle_t}.
$$
每增添一枚正插入，第一项的比值不减，第二项的比值不增。这用的是一整份带其余正插入的比较，见[同一有限图证明](meeting.md#反号腿与有限图比较)。所以 (1) 加上 (3)、(2) 首行后给
$$
       \sup_{t\in\{1,2,\ldots\}}\limsup
                 \max_{i\ne j\in S}\frac{H_{ij,S}(t)}{W_S}<\infty
                      \qquad(S\subset A).                          \tag{5}
$$

## 一根弱臂保护另一根

先记一份有限图不等式。令 $Q$ 为任何初始表，$H=\sqrt2 t F$ 是 $X$ 轴上的实场，记 $K^Q_{ab}(t)=\langle Y_aY_b\rangle_{Q,H}$。在 $Q$ 上读 $u_j\to F$ 的归一普通桥，所到图记 $Q'$，期望记 $\mathbb E_j^Q$。给任意 $u_i\ge0$，
$$
 \begin{aligned}
   \mathbb E_j^Q\!\left[\frac{P_{Q'}(t)}{P_Q(t)}
        \left(K^{Q'}_{u_i F}(t)-K^Q_{u_i F}(t)\right)^2\right]
       &\le \frac{K^Q_{u_j u_i}(t)V_Q(u_i,F)}
                         {t^2 V_Q(u_j,F)} .
 \end{aligned}                                                       \tag{6}
$$
这是[弱端反向比较](relative.md#旧桥的起窗也任意弱)中取一枚非负探针，纵场强度为 $\sqrt2 t$。不要求两份起窗相互分离。另有
$$
        1\ge K^Q_{u_iF}(t)/V_Q(u_i,F)
                           \ge(1+t^2\sqrt{\Delta_Q(F)})^{-1}
                                                                    \tag{7}
$$
由单弱腿交错和旋转给出。

现在按 $B\subset A$ 的大小归纳 (2) 后两行，设它们在 $B$ 上成立，取 $j\notin B$，令 $Q=q_B$。由 (2) 第二行，$\mathbb P_{B\cup\{j\}}$ 在 $B$ 上的边缘与 $\mathbb P_B$ 总变差相近。确实密度比为
$$
            V_Q(u_j,F)\frac{W_B}{W_{B\cup\{j\}}}.
$$
给定 $B$ 以后，$j$ 的路正按 (6) 所用的单桥读出。$Q$ 在边缘高概率下有 $V_Q(F,F)-G\to0$ 和 $\Delta_Q(F)\to0$，故由[单弱端末图 (3)](../arrival/linear.md#结论)，$Q'$ 也有同一结论。这里先在 $Q$ 上按 $V_Q(F,F)$ 规范，从一根任意弱腿开始，故无须控制 $V_Q(u_j,F)$ 的绝对下界。

对另一个 $i\notin B\cup\{j\}$，注意精确等式
$$
    \int P_Q(t)\,K^Q_{u_j u_i}(t)\,d\Pi_B
                    =P(t)H_{ij,B\cup\{i,j\}}(t).                  \tag{8}
$$
横向两腿必须直接相连，故可移到与 $B$ 同一表上。把 (6) 乘 $P_Q(t)V_Q(u_j,F)/P(t)$ 后按 $\Pi_B$ 积分。只保留 $V_Q(u_i,F)\le2W_i$ 的部分，用 (8) 得
$$
 \begin{aligned}
   &\mathbb E_{B\cup\{j\}}
       \left[\mathbf1_{\{V_Q(u_i,F)\le 2W_i\}}
       \frac{P_{Q'}(t)}{P(t)}
       \frac{|K^{Q'}_{u_iF}(t)-K^{Q}_{u_iF}(t)|^2}{W_i^2}\right]\\
   &\hspace{18mm}\le
       \frac{2H_{ij,B\cup\{i,j\}}(t)}{t^2 W_i W_{B\cup\{j\}}}.
 \end{aligned}                                                       \tag{9}
$$
右边对每个固定正整数 $t$ 的上极限至多 $C/t^2$，常数由 (5) 和首行给出。左边的指示依概率趋一，场配分比也趋一。由 (7)，两份 $K$ 分别与对应无场响应的比趋一。依次取图列极限再送 $t\to\infty$，得 $V_{Q'}(u_i,F)/W_i\to1$ 依概率。其期望为
$W_{B\cup\{i,j\}}/(W_iW_{B\cup\{j\}})\to1$，故也在一次均值成立。归纳从 $B=\varnothing$ 开始，至此完成。

对于整批路径的结论，每删最后一条桥，只比较上面已得的边缘密度比。有限次总变差三角即得任一子表。反向按相同的条件概率核补回每条桥也不增加总变差，故逐步归一的说法也成立。

## 用于交错停法

按[活动端的续接](meeting.md#记号与结论)的牛顿平台和共同终窗试验，把 $A$ 取成停下以后还未读完的编号，$u_i$ 取其实际活动点，初始表取 $q$。则 (2) 成立，数值式理解为依停下时的报告概率收敛，积分式和总变差均先在每个报告上计算，再按报告取依概率收敛。确实 (1) 中的直接连接比在每个固定 $t$ 与零场之差都依概率趋零，零场比紧，见[换接 (5)–(6)](meeting.md#把两根已读臂接成一条)。当前 $V_q(F,F)$ 恢复，亏损消失。若有正概率违反任何结论，可先选取零场比有统一上界的一批违例，再依次要求有限多个正整场强的误差趋零，选成一份满足全部有限图假设的确定性违例列，矛盾。

特别地，先给报告，再把任一批未完成臂实际读完，其他每个活动点与 $F$ 的二点相对读以前都趋于一。按初图上的实际共同表试验也有这个依概率结论，因为刚才已证明留下来的那批臂的真实边缘与其自身的共表测度总变差趋零。各比值本身在真实边缘上未声称一致可积。
