# 两组纵场的共同配偶数

**有限图推导，待复核。** 在有限铁磁 XY 图上取 $h=u+v+w$，三组非负纵场在同一点也按不同标号分开。记 $K_{ij}=\langle Y_iY_j\rangle_h$，$C_{ij}=\operatorname{Cov}_h(X_i,X_j)$。在[两次独立配对](../../lee/partner.md#两次独立配对)的同场图上，$B_{uv}$ 为两层重复的无序场端对中一端属于 $u$、另一端属于 $v$ 的对数。则
$$
 E B_{uv}=2 u^{\mathsf T}C v,\qquad
 \boxed{\ \operatorname{Var} B_{uv}\le C_0 u^{\mathsf T}K v.\ }       \tag{1}
$$
$C_0$ 为绝对常数。此处及下文 $u^{\mathsf T}K v$ 用两组场都在时的横向二点核。估计不含 $u^{\mathsf T}K u$、$v^{\mathsf T}K v$，也不需要在场强上取平均。后者两项在大面积硬端上可以很大。

证明分为三步。给定底图的方差只需平衡定向的四腿不等式。底图均值投影自另一个双份模型的有号路数。该模型的方差由逐点删除时的末端鞅来控制。

## 底图给定时

给定全部普通边重数、场端重数及标签 $n$，写 $p_{ab}$ 为单层的互配概率，$p_{aa}=0$。以下记 $a\in u$ 表示端点 $a$ 属于第一组，$b\in v$ 类同。令
$$
 A(n)=\sum_{a\in u,b\in v}p_{ab},\qquad
 F(n)=E[B_{uv}\mid n]=\sum_{a\in u,b\in v}p_{ab}^2.
$$
[两次独立配对 (2)](../../lee/partner.md#两次独立配对)逐组标记即给
$$
 EA=2u^{\mathsf T}K v,\qquad EF=2u^{\mathsf T}C v.
$$

固定 $a,b$，对另外两枚互异的端点 $c,d$，令 $\rho_{ab|cd}$ 为单层同时配成这两对的概率，$b_4$ 是四个定向号乘积的条件期望。开迹独立反向和[两次定向的分色 (3)](../../large-charge/derivative.md#两次定向的分色)给
$$
 b_4=\rho_{ab|cd}+\rho_{ac|bd}+\rho_{ad|bc}\ge p_{ab}p_{cd}.
$$
对所有避开 $a,b$ 的互异有序 $c,d$ 求和。第一项的和为 $(N-2)p_{ab}$，$N$ 是全部端点数。后两项的和至多二，因为各自的两枚配偶已确定。又 $\sum_{c,d}p_{cd}\ge N-4$，故
$$
 \sum_{c,d}(b_4-p_{ab}p_{cd})\le 4.
$$
对 $c\in u,d\in v$ 且四标号互异，两对重复事件的协方差等于 $\rho_{ab|cd}^2-p_{ab}^2p_{cd}^2$，至多为 $2p_{ab}(b_4-p_{ab}p_{cd})$。共一端的协方差非正，同一对方差至多 $p_{ab}^2$。于是
$$
 \operatorname{Var}(B_{uv}\mid n)\le 9 A(n).                        \tag{2}
$$

## 双份单体二聚图

先在任意有限二分图 $G$ 上赋非负边权 $w_{ij}$ 和单体权 $m_i=\sum_\alpha m_i^\alpha$，$\alpha$ 走遍 $u,v,w$ 三组。各单体也保留组名。配分函数为 $Z_G$，先令单体权全正。选红蓝两份独立匹配，叠加的开路有两个单体端，同一顶点两色都是单体时视作零步开路。用 $\eta_i=\pm1$ 区分二分图两侧，$D_a=\pm1$ 区分单体端的红蓝色。给定无色叠加，每条开路都能独立交换两色，且一条开路两端的 $\eta D$ 互为反号。必要时给重合的两枚端点另取均匀顺序标签。

记 $\mathcal P$ 为一端 $u$ 一端 $v$ 的开路集合，令
$$
 N_{uv}=|\mathcal P|,\qquad
 L_{uv}=\sum_{\gamma\in\mathcal P}\sigma_\gamma,\qquad
 \sigma_\gamma=-\eta_{i(\gamma)}\eta_{j(\gamma)}.
$$
以下证明
$$
                  \operatorname{Var}_G L_{uv}\le C_1 E_G N_{uv}.    \tag{3}
$$
将权 $m_i^u,m_i^v$ 分别乘 $e^t,e^r$，记对应偏导为 $\partial_u,\partial_v$。在单份图上记两组单体总数为 $M_u,M_v$，则
$$
 E_G L_{uv}=E_G[(M_u^{\rm red}-M_u^{\rm blue})(M_v^{\rm red}-M_v^{\rm blue})]
            =2\partial_u\partial_v\log Z_G .                        \tag{4}
$$
第一式由开路换色，第二式由独立性。

一条从 $i$ 处的 $u$ 单体到 $j$ 处的 $v$ 单体的简单路 $\gamma$ 出现的概率是
$$
 \pi_\gamma=2m_i^u m_j^v\prod_{e\in\gamma} w_e\,
                       (Z_{G-\gamma}/Z_G)^2,
$$
包括 $i=j$ 的零步路。保留此路后其余两份匹配在删掉全部路顶点的图上仍独立。因此
$$
 \begin{aligned}
 \operatorname{Var}_G L_{uv}-E_G N_{uv}
   &=\sum_\gamma \sigma_\gamma\pi_\gamma
                     (E_{G-\gamma}L_{uv}-E_G L_{uv})\\
   &=\sum_\gamma \sigma_\gamma\pi_\gamma
                       \partial_u\partial_v\log\pi_\gamma.          \tag{5}
 \end{aligned}
$$
只计正概率路。下面直接上盖末行逐项取绝对值后的和。

## 从单体根逐点删除

给定 $i$ 的红单体属于 $u$，从此根读蓝匹配，若未终止就在下一点读红匹配，逐步交替。记当前余图为 $H$，当前点为 $x$，
$$
 r_x(H)=Z_{H-x}/Z_H=
          \left(m_x+\sum_{y\sim x}w_{xy}r_y(H-x)\right)^{-1}.
$$
从此状态以概率 $m_x^\alpha r_x(H)$ 终止在组 $\alpha$，或以概率 $w_{xy}r_x(H)r_y(H-x)$ 转到 $(H-x,y)$。这是按匹配在根的选择作条件化，也可见[删点递归 (3)](../../embedding/magnetic.md#两个方向的源可以分开)。一条从 $u$ 到 $v$ 的指定路概率 $\pi_\gamma$ 等于 $2m_i^u r_i(G)$ 乘此过程读出它并终止于 $v$ 的概率。

令 $k$ 为已作出的选择数，把终止也算一次选择。写 $\mathcal F_k$ 为当前信息，$E_k$ 表从此处的条件期望。终止时刻记为 $\tau$。在未终止处记
$$
 q_k^\alpha=-\partial_\alpha\log r_x(H),\qquad
 R_k=\partial_u\partial_v\log r_x(H).
$$
在终止状态置 $q_\tau^\alpha=-\mathbf1_{\{\text{终点组为 }\alpha\}}$，$R_\tau=0$。递归中求和各项的对数导数正是 $-q_{k+1}^\alpha$。取一、二次导数得
$$
 q_k^\alpha=-E_k q_{k+1}^\alpha,\qquad
 R_k=-E_k R_{k+1}-c_k,\qquad
 c_k=\operatorname{Cov}_k(q_{k+1}^u,q_{k+1}^v).                    \tag{6}
$$
故 $M_k^\alpha=(-1)^k q_k^\alpha$ 是有界鞅，末值的绝对值恰为相应终点指示量。写 $P_k=E_k\mathbf1_{\{\text{终点组为 }v\}}$。下节将证
$$
             E\left(\sum_{k<\tau}|c_k|\right)^2\le C P_0 .         \tag{7}
$$

从 (6) 得 $(-1)^k R_k+\sum_{\ell<k}(-1)^{\ell+1}c_\ell$ 是鞅。由末值和 (7)，
$$
 R_0^2+E\sum_{k<\tau}\operatorname{Var}_k R_{k+1}\le C P_0.
$$
每个选择概率的混合对数导数是 $R_k+R_{k+1}$，包括终止时。此量分为 $R_{k+1}-E_k R_{k+1}$ 和 $-c_k$。从而
$$
 E\left[R_0+\sum_{k<\tau}(R_k+R_{k+1})\right]^2\le C P_0.
$$
在终点属于 $v$ 时，中括号正是 $\partial_u\partial_v\log\pi_\gamma$。用 Cauchy 乘上终点指示量，所得一阶矩至多 $C P_0$。最后乘 $2m_i^u r_i(G)$ 对根 $i$ 求和，给出 (5) 末行的绝对和至多 $C E_G N_{uv}$。这就从 (7) 得到 (3)。

## 末端号的协方差

在 (6) 记 $A=M^u,\ B=M^v$，且 $\Delta A_k=A_{k+1}-A_k$，$\Delta B_k$ 同理。置
$$
             d_k=E_k|\Delta A_k\Delta B_k|\ge |c_k|.
$$
鞅等距和 $|A_\tau|\le1,\ |B_\tau|^2=P_\tau$ 给
$$
 E_k\sum_{\ell\ge k}d_\ell\le\sqrt{P_k}.
$$
求和在终止时截止。按较早的时刻求平方和，再设 $H_k=\max(P_k,P_{k+1})$，得到
$$
 \begin{aligned}
 E\left(\sum_k d_k\right)^2
 &\le 2\sum_k E d_k\sqrt{P_k}\\
 &\le 2\left(E\sum_k (\Delta A_k)^2 H_k^{3/2}\right)^{1/2}
        \left(E\sum_k (\Delta B_k)^2 H_k^{-1/2}\right)^{1/2}.       \tag{8}
 \end{aligned}
$$
在 $H_k=0$ 处相应项取零。

对第一个因子，任取 $0<t<1$，停在 $P_k$ 首次达到 $t$ 的时刻。达到的概率至多 $P_0/t$。达到前的最后一步增量平方至多四，从达到时刻往后的平方和条件期望至多一。故
$$
        E\sum_{k:H_k\ge t}(\Delta A_k)^2\le 5P_0/t .
$$
按 $\tfrac32\sqrt t\,dt$ 积分给所需上界 $15P_0$。

对第二个因子，取凸函数 $f(b,p)=b^2/\sqrt{p+\epsilon}$，$\epsilon>0$。直接对 $dp$ 配方有
$$
       d^2 f\ge \tfrac23(p+\epsilon)^{-1/2}(db)^2 .
$$
从 $(B_k,P_k)$ 向 $(B_{k+1},P_{k+1})$ 用带积分余项的 Taylor 公式，线性项在条件期望中消失。相加得
$$
 E\sum_k(\Delta B_k)^2(H_k+\epsilon)^{-1/2}
       \le 3 E f(B_\tau,P_\tau)\le3P_0 .
$$
令 $\epsilon\downarrow0$。代回 (8) 即证 (7)，从而 (3) 成立。零单体权由有限图的连续性处理，只要求配分非零。

## 克隆极限与投影

回到 XY。按[二分匹配表示 (1)–(2)](../../sector/matching.md#匹配表示)，每点用 $l$ 对克隆，单体三组权在两侧均取 $u_i/2,v_i/2,w_i/2$。取两份独立匹配，只保留所有跨点边的重数和各组单体的重数，忘掉红蓝、方向及克隆号。在每个同类的重数内另取独立均匀标签，得粗图 $n$。单体端号 $\eta_a$ 按所在克隆侧读，边的号 $\eta_e$ 按从正克隆到负克隆的定向对照固定参考读。$D$ 在单体和边上一律表示红蓝号。

固定 $n$ 及所有号的指派。克隆表示逐系数收敛到两份独立的 XY 定向展开。因此在 $l\to\infty$ 后，给定 $n$，各副本分别逐点平衡的所有号指派等权。具体地，若某一物理副本在一点有 $k$ 正腿和 $k$ 负腿，选克隆的局部因子为
$$
       (k!)^2 [t^k]\prod_{\nu\le l}(1+c_\nu t)\longrightarrow1
$$
而不平衡时为零。其余边权和各组单体权不随号改变，标签使阶乘也只依赖 $n$。平衡条件等价于 $\eta$ 与 $\eta D$ 两套定向分别平衡，所以它们条件独立均匀。这也表明 $n$ 的极限分布正是 (2) 所用底图。

对 $a\in u,b\in v$，给定粗图后的开路换色给
$$
 \begin{aligned}
 \Pr_l(a\leftrightarrow b\mid n)
       &=-E_l[\eta_a D_a\eta_b D_b\mid n]\longrightarrow p_{ab},\\
 E_l[-\eta_a\eta_b\mathbf1_{\{a\leftrightarrow b\}}\mid n]
       &= E_l[D_a D_b\mid n]\longrightarrow p_{ab}^2 .
 \end{aligned}
$$
第二式的极限用了两套定向的独立性。因此 $E_l[N_{uv}\mid n]\to A(n)$，$E_l[L_{uv}\mid n]\to F(n)$。场端总数的一切固定阶矩一致有界，由克隆配分在任意固定倍场处的收敛及原配分的正下界可得。又上述计数都由场端总数上盖，且粗图概率逐项收敛到概率分布，故可在前两阶矩中传极限。由 (3) 与方差的条件投影，
$$
       \operatorname{Var} F
          \le\liminf_{l\to\infty}\operatorname{Var}_l L_{uv}
          \le C_1 EA .
$$
结合 (2) 得 (1)。这里用到的两种开路只经条件均值比较，未假定它们在给定粗图后有相同的联合配对律。

## 两组场的纵向二荷响应

用[局部方差检验](../surplus/local.md)中的 $U_i,S,T,Q,D,Q_*,w_i$，此处 $w_i$ 改指该文的观测点权。写 $U_{i,u},U_{i,v}$ 为纵场沿 $u,v$ 方向在 $h$ 处的一阶导数，$U_{i,uv}$ 为相应的混合二阶导数。则
$$
 \boxed{\quad
      \sum_i w_i U_{i,u} U_{i,v}
            \le C_2\sqrt{(Q+D)\,u^{\mathsf T}K v}.
       \quad}                                                       \tag{9}
$$
在两份场 $h\pm(tu+rv)$ 的展开中保留 $tr$ 项。按[二阶系数](../surplus/local.md#二阶系数)逐项取含一个 $u$ 端、一个 $v$ 端的无序对，得到
$$
 \begin{aligned}
  \operatorname{Cov}(S,B_{uv})
    &=2\sum_i w_i (U_i U_{i,uv}-U_{i,u}U_{i,v})+4 A_{uv},\\
  \operatorname{Cov}(T,B_{uv})
    &\ge \sum_i w_i U_i U_{i,uv}.
 \end{aligned}
$$
其中 $A_{uv}=2E\sum_{\gamma} p_\gamma\sum_{\eta\ne\gamma} I_{\gamma\eta}$ 在外层和只计两端分属 $u,v$ 的开迹。第二行用的是每个重复对分别有确定符号的[两枚对角标记余项](../surplus/response.md#取同一对端点的系数)。用[交点补配](../conductance/contact.md#交点上的两次配对)，如同[局部方差检验 (4)](../surplus/local.md#只动所选场端)仅保留这类端点对即有 $A_{uv}^2\le 2Q_* E B_{uv}$。两行相减，利用 (1)、$C_{ij}\le K_{ij}$ 和 $\operatorname{Var}(S-2T)\le3Q+4D,\ 2Q_*\le3Q$ 得 (9)。

若在内区估计中已有 $Q+D\lesssim R^3s^3b_s^4$，取边长 $R$ 的体窗上点权为一，则 (9) 右侧除以 $R^3 b_s^2$ 后至多是常数倍的 $\sqrt{u^{\mathsf T}K v/(R/s)^3}$。这是两种纵向斜率的乘积估计。尚未由此控制硬面磁化，因为在场强已饱和时纵向斜率可小，而且右侧尚需两组场实际的横向贯穿量。
