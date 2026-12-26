# 厚方环的一段里，两张真实角图的能量方差差额

研究推导，待复核。三维最近邻零场 XY。取普通角图和只在远处切口加实角的角图，两张图都有正的 Gibbs 密度。将左臂中一小段的键强统一改变，可以使这段上的总能量均值差趋零，方差差额除以均值差却严格快于对数增长。两张图的配分比落在固定正紧区间。对应的单键改权只使用**两份普通真空**的合计表。本页先给出不假设开温带的结论，最后才使用开温带的全格衰减。

## 结论

取[厚方环](winding.md#结论) $V_R$，厚度比例固定为一，$R$ 沿正下密度的二进半径列趋于无穷。记 $L=\log R$。任取 $l_R\to\infty$ 且 $l_R\le\log L$，取 $w=\lceil l_R L\rceil$。存在
$$
       \beta_+>\beta_\chi,\qquad 0<s<\beta_+,\qquad
            s,\beta_+\longrightarrow\beta_\chi
$$
及一个 $d\in[-R,-R/2]$，使得以下结论成立。取 $D$ 为左臂中
$$
         -6R\le a\le-2R,\qquad d\le b\le d+w,\qquad |z|\le R
$$
的全部内部最近邻键，含三个方向。$D$ 内强度同为 $s$，其它键同为 $\beta_+$。相位 $A=t\omega$，其中 $\omega$ 是从 $b=0$ 到 $b=1$、$a<0$ 的穿键指示，$t=\pi 2^{-j}$，$0\le j\le C L$。写
$$
 \begin{aligned}
  Z_A&=\int\exp\big(\sum_e J_e\cos(\nabla_e\theta+A_e)\big)\,d\theta,
       &H&=\log(Z_0/Z_A),\\
  C_e&=\cos\nabla_e\theta\quad(e\in D),&
              S&=\sum_{e\in D} C_e,\qquad
       h_e=\partial_{J_e}H,\quad D_E=\sum_{e\in E}\partial_{J_e}.
 \end{aligned}
$$
存在固定 $\lambda>0$ 和 $c>0$ 使
$$
 \boxed{\begin{aligned}
   &c\le Z_A/Z_0\le1-c,\qquad h_e\ge0,\\
   & R^{-2\lambda}\le D_DH
             =\langle S\rangle_0-\langle S\rangle_A\le R^{-\lambda},\\
   &\frac{\operatorname{Var}_A S-\operatorname{Var}_0 S}
            {(\langle S\rangle_0-\langle S\rangle_A)\log R}
                                                  \longrightarrow\infty .
 \end{aligned}}                                                       \tag{1}
$$
这里下标 $A$ 指按 $Z_A$ 的真实角积分归一。相位切口距 $D$ 有 $R$ 阶距离，两张图在 $D$ 周围的局部作用完全相同。

可以另取 $e\in D$ 和 $B\subset D\setminus\{e\}$，使 $\{e\}\cup B$ 的最小键距趋于无穷，
$$
 \boxed{\begin{gathered}
       h_e\ge R^{-10},\quad 0<h_f\le h_e\quad(f\in B),\qquad
       K_{ef}=\operatorname{Cov}_A(C_e,C_f)
                        -\operatorname{Cov}_0(C_e,C_f)>0,\\
                \frac{\sum_{f\in B}K_{ef}}{h_e\log R}\longrightarrow\infty .
 \end{gathered}}                                                       \tag{2}
$$
以下先证明这两式，再给出在一个位置改权的版本。

## 在一批角中选取起点

记 $F(t)=1-Z_{t\omega}/Z_0=1-\mathbb E_0\cos(tW)$，$W$ 是切口净数，此处 $\mathbb E_0$ 表物理真空流期望。对任何 $t$，$H$ 和 $F$ 均随真键强度不减，见[相位比较](signal.md#相位的单键响应)。所有强度相等且 $\beta\ge\beta_\chi$ 时，[厚方环奇通量 (2)](../secondaxis/annulus.md#结论和输入)给 $F(\pi)\ge c_0>0$。有 $F(2t)\le4F(t)$。另外真空角积分对相位取二阶导数给
$$
           \mathbb E_0 W^2\le \sum_e J_e\omega_e^2\le C R^2
$$
在 $\beta\le\beta_\chi+1$ 时成立。确实减掉的项是一项正弦和的角方差。故在 $0\le j\le C L$ 的角中总有一个使 $c_0/8\le F(\pi2^{-j})\le c_0/2$，取最后一个达到下门槛的指标即可。

取 $\epsilon_R\downarrow0$，$\epsilon_R\ge 1/L$，其慢速条件在下节选定。在 $[\beta_\chi,\beta_\chi+\epsilon_R]$ 上只对每角满足上述门槛的部分积分齐次导数 $\partial_\beta H$，积分各至多为固定常数。所有角加起来至多 $CL$，而其门槛集合覆盖整个区间。因此可选 $\beta_+>\beta_\chi$ 和一个 $t$ 使门槛成立且
$$
                         \sum_e h_e\le CL/\epsilon_R .
$$
在左臂的指定深度范围内排出至少 $c' R/w$ 个互不相交的候选 $D$。故有一个在起始图上满足
$$
                    D_D H\le C w L/(R\epsilon_R)\le R^{-3\lambda},
$$
例如可取 $\lambda=1/5$。固定此角和这段，此后只降低该段内的键强。

## 强度降到磁化率起点以下

对于固定 $u\in(0,\beta_\chi)$，将 $D$ 内所有强度换成 $u$。其余键仍不超过 $\beta_\chi+1$。有
$$
               \Pr(W\ne0)\le C_u R^4 e^{-m_u w},\qquad m_u>0.       \tag{3}
$$
在真空有向流中逐点均匀配对入出半边，若 $W\ne0$ 则至少一条闭迹绕孔非零。左臂两端横截面处各留一条穿入和穿出步。从一次走进这段到下一次走出，必须有一次走进走出的截面不同，否则该圈的代数绕数为零。选此两步。按[打开一步的闭迹](../secondaxis/circulation.md#配对步数)，拿去第一步后，余下是一份普通有源开迹，乘该步强度的一半。以第二步为标记，在这一步之前只走 $D$，用[受限开段 (4)](stack.md#一段普通开迹限制在子图的代价)上界，第二步以后用点积至多一。横跨 $D$ 的点积至多为全格 $u$ 的 $C_u'e^{-m_u w}$，由磁化率有限时的指数衰减。两步至多有 $C R^4$ 种位置和方向，这就证明 (3)。

因此 $\epsilon_R$ 可取足够慢，使得 $s_-=\beta_\chi-\epsilon_R$ 时 (3) 趋于零。例如对每个充分大的整数 $n$ 固定 $u=\beta_\chi-1/n$，因 $w/L\to\infty$，自某个尺度以后 (3) 小于 $1/n$。逐次延后这些起点并保持 $L\ge n$ 即可。于是终图 $F(t)\to0$，故 $H\to0$。

## 从小均值差读出方差差额

设段内共同强度为 $s$，区间为 $[s_-,\beta_+]$。在起点有 $H\asymp1$ 且 $D_DH\le R^{-3\lambda}$，终点 $H=o(1)$。向下降强时 $D_DH$ 必先达到 $R^{-2\lambda}$ 再到 $R^{-\lambda}$。在首次到达后者之前，$H$ 与初值至多相差 $2\epsilon_R R^{-\lambda}$。在此前最后一次较低门槛与第一次较高门槛之间，对 $\log D_DH$ 用中值定理，得到
$$
                      -D_D^2H\ge \frac{\lambda L}{2\epsilon_R}D_DH .
                                                                    \tag{4}
$$
因为 $A$ 在 $D$ 上为零，$-D_D^2 H$ 正是两张真实角图按 (1) 所列顺序的方差差额，这就证明 (1)。

由[相位平方展开 (4)](signal.md#相位的单键响应)，$Z_AZ_0\,h_e$ 关于全图强度有非负系数，已除掉求导的那一条键的一次方。于是
$$
                      K_{ef}=-\partial_{J_f}h_e
                               \le 2\min(h_e,h_f),                  \tag{5}
$$
包括对角。任取趋于无穷的 $m$，$m^3=o(L/\epsilon_R)$。由 (5)，距小于 $m$ 的键对只付 $C m^3 D_DH$。用[精确二点入选率](../fidelity/matching.md#用精确的两点抽样率处理二阶项的符号)选最小间距 $m$ 的独立集，再分成不交两组，和[单个子层](onset.md#匹配及亏量)相同，保留
$$
       -D_{E_1}D_{E_2}H
          \ge c' m^{-3}(L/\epsilon_R)D_{E_1\cup E_2}H>0 .
$$
也可仅在抽样前对正项操作。把每对正项交给 $h$ 大的一端，略去接收端 $h_e<R^{-10}$ 的项，由 (5) 和 $|D|\le C R^3$ 至多损失 $C R^{-4}$。对剩余正项按二点入选率取期望，按入选接收端的一阶和取加权平均，便有 (2) 的单键选择，右侧比值至少 $c'm^{-3}/\epsilon_R$。取 $m=\lceil\epsilon_R^{-1/6}\rceil$ 即可。

## 两份普通真空上的改权

取两份独立的无相位真空有向 Taylor 流，合计无向次数为 $k$，同一键上的所有副本均匀编号。给定 $k$ 后，另取均匀平衡定向 $\sigma$，$a$ 表示一枚有编号副本，$\sigma_a=\pm1$。在相位指数中对同一底边先将方向号求和。令
$$
    Y_e(k)=\sum_{a\in e}
       \left|\mathbb E[\sigma_a e^{\mathrm i A\cdot \sigma/2}
                                                \mid k]\right|^2,\qquad
    \frac{d\nu_e}{dP_{0,0}}=\frac{Y_e}{\mathbb E_{0,0}Y_e}.
$$
在 (2) 的 $e$ 处作此改权。有
$$
      0\le Y_e\le k_e,\qquad
      \mathbb E_{0,0}Y_e=J_e e^{-H} h_e\ge c' R^{-10},\qquad
      \frac1{\log R}\sum_{f\in B}
             \big(2\mathbb E_0 N_f-\mathbb E_{\nu_e} k_f\big)
                                                 \longrightarrow\infty .
                                                                    \tag{6}
$$
中式正是[两列纯虚平方 (4)](signal.md#相位的单键响应)。对不同键 $f$ 求导，因 $Y_e$ 给定合计表后与温度无关，得
$$
             2\mathbb E_0 N_f-\mathbb E_{\nu_e} k_f
                          =J_f(h_f+K_{ef}/h_e).
$$
这也证明 (6) 的每项为正。这里的真空和改权都没有给任何点加外荷。

## 开温带内的平方行和

若 $\beta_\chi<\beta_c$，所有上述键强最终不超过 $\beta_c$。取[全格严格幂](../xy/endpoint.md#结论) $1<p<3/2$。任给 $0<\gamma<2p-2$，可同时使 (2) 的单键比值 $\sum_{f\in B} K_{ef}/h_e$ 和 (6) 的总亏量至少为 $c_\gamma L^\gamma$，并有
$$
       \sup_{i\in \{e\}\cup B}\sum_{f\ne i,\ f\in\{e\}\cup B}
             (1+\operatorname{dist}(i,f))^{-2p}\longrightarrow0 .
$$
确实取 $m^3\asymp L^{3-2p+\delta}$，其中 $0<\delta<2p-2-\gamma$。在半径 $r\ge m$ 的盒内，选中键数至多 $C m^{-3}r^2\min(w,r)$。按二进求和给行和至多 $C m^{-3}w^{3-2p}=o(1)$。由 (4) 到 (6) 得余项。这里为使平方行和趋零，所得增长幂低于一。未同时得到这一行和与超对数下界。特别 (1)、(2)、(6) 本身不含开温带假设，不能单独用它们区分强侧是否已经有序。
