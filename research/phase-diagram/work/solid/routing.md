# 两个不交奇方格附近，反向键的费用由原键支付

研究推导，待复核。续[单轴反射的整键比较](hinge.md)。在真实三维格图中，若一条键固定距离内有两块不共顶点的奇方格，则向这条键添加另一种反射符号时，任一有界外荷的响应，都可由**这一条键在原背景中的响应**支付，指数损失可任意小。两方格以外的反射表完全任意。证明不把有挫折的图换成平移不变图。

## 局部比较

取三维格点的实心立方盒 $\Lambda$，自由边界。每条最近邻边 $f=ij$ 的相互作用为 $J_f\cos(d_f\cdot\theta)$，$d_f=i-\epsilon_f j$，$\epsilon_f=\pm1$，$0<a\le J_f\le B$。记反号表 $A=\{f:\epsilon_f=-1\}$，奇方格指四边符号乘积为负的单位方格。固定格点 $o$，置 $B_l=\Lambda\cap(o+[-l,l]^3)$，$H_l$ 为其内部的全部键。设 $B_{l_0}$ 包含两块不共顶点的奇方格，$l_0\ge1$ 固定。指定任一真实键 $e\in H_{l_0}$。

对整数荷 $q$，$\|q\|_1\le k_*$，记 $c_A(q)=\langle\cos(q\cdot\theta)\rangle_A$。向原图增加一项 $t\cos(d\cdot\theta)$ 后记为 $c_t(q)$，其中 $d$ 是任意支于 $B_{l_0}$ 且分量之和为偶数的整数表。特别允许 $d=i+\epsilon_e j$，$e=ij$。对任意 $0<\eta<1$，有
$$
 \boxed{\quad 0\le\partial_t c_t(q)
             \le C_\eta [\partial_{J_e}c_A(q)]^{1-\eta}
                              \qquad(0\le t\le B).\quad}             \tag{1}
$$
常数只依赖 $a,B,l_0,k_*,\eta$，不依赖 $d$ 的大小、盒的大小或其它符号。右侧只在 $t=0$ 计算，且不要求 $q$ 两端远离所用局部盒。

## 指定净荷的整数流

在 $H_l$ 上写 $D$ 为各列等于 $d_f$ 的整数矩阵，$l\ge l_0$。给每个 $v\in B_l$ 非负整数 $b_v$，令 $h$ 为 $B_l$ 上的整数表，满足
$$
               |h_v|\le b_v,\qquad \sum_v h_v\in 2\mathbb Z .
$$
则存在整数表 $P$ 满足
$$
 \begin{aligned}
              DP&=h,\qquad
       \sum_{f\in H_l}|P_f|\le C l\left(|B_l|+\sum_{v\in B_l} b_v\right),\\
   \left|\sum_{f\in T} D_{vf}P_f\right|&>b_v
         \qquad(\varnothing\ne T\subsetneq \{f\in H_l:f\ni v\}).
 \end{aligned}                                                       \tag{2}
$$
这里 $C$ 是绝对常数。因单点有至少两条内边，(2) 使每个 $P_f\ne0$。只要将 $P$ 的一部分边反向，若既非全反也非全不反，则所得净荷至少一处分量模超过 $b_v$。确实在某点有非空真子集 $T$ 被反向，净荷变成 $h_v-2\sum_{f\in T}D_{vf}P_f$。

先说明在 $H_l$ 以及其中删去任一点后的图上，总量为偶数的任意荷 $w$ 都能用总绝对流量至多 $Cl\|w\|_1$ 的整数流实现。两种图都连通且直径至多 $Cl$。长方盒内的最短路若经过所删点，可用其邻点之间长至多四的绕路替代，盒在各方向均至少有两层。两块奇方格中至少保留一块。沿最短路把每枚单位荷一路移到保留奇方格的指定角点，经过负边时荷的符号改变，集中到角点的余荷仍是偶数。沿这块奇方格绕一圈的流可以只在此点留下正二或负二的净荷，故可付上述费用实现全部余荷。

由此先取 $DP^0=h$。对 (2) 中每个条件 $(v,T)$，能找到 $\|z\|_1\le Cl$、$Dz=0$ 的整数流，使该条件的线性式在 $z$ 上取一。取 $T$ 内一条边在 $v$ 贡献一，$T$ 外一条在 $v$ 贡献负一，两个邻点的余荷总量是偶数。在去掉 $v$ 的图上按刚才的方法抵消即可。

将这些流任意编号为 $z_1,\ldots,z_K$，取 $P=P^0+\sum_i n_i z_i$。对每个条件，最后一个在线性式中系数非零的 $n_i$ 负责使它成立。按序指定 $n_i$ 时，对于每个此时负责的条件 $(v,T)$，前面都已固定，后面都无影响，所禁的整数至多有 $2b_v+1$ 个。取不被禁止的最小非负整数，因每点条件数至多 $62$，
$$
             \sum_i n_i\le 62\sum_v(2b_v+1).
$$
这与各流的长度界一起给出 (2)。

## 只保留边界可见的 Fourier 项

记 $C_f(\alpha)=\cos(d_f\cdot\alpha)$、$S_f(\alpha)=\sin(d_f\cdot\alpha)$，整数表下标也用同一记号。对非负整数重数 $k=(k_f)$ 及 $m\ge0$，置
$$
 \begin{aligned}
      L(k,m)&=\int S_q S_d C_d^m\prod_{f\in E} C_f^{k_f}\,d\alpha,\\
      L_e(k')&=\int S_q S_e\prod_{f\in E} C_f^{k'_f}\,d\alpha .
 \end{aligned}
$$
$E$ 为全部真键，积分按积 Haar 概率。把 $H_l$ 外的因子和 $S_q$ 记入线性泛函
$$
       \mathcal L(T)=\int S_q T\prod_{f\notin H_l} C_f^{k_f}\,d\alpha .
$$
余下的 $S_d C_d^m\prod_{f\in H_l} C_f^{k_f}$ 是奇实三角多项式。将其写成 $\sum_h a_h S_h$，可取 $\sum_h |a_h|\le1$，这是逐项乘开复指数的绝对系数和上界。每个 $h$ 都支于 $B_l$ 且分量和为偶数。若某点有
$$
                  |h_v|> b_v:=|q_v|+\sum_{f\ni v,\ f\notin H_l} k_f
$$
则 $\mathcal L(S_h)=0$，由在该点积分即可。这里 $\sum_v b_v$ 至多为 $k_*$ 加上**穿出此盒的键重数总和**。

对每个余下的 $h$ 用 (2)。乘开下面左侧各项的 Fourier 指数，除了取 $P$ 或全反 $-P$ 之外，其余项都被 $\mathcal L$ 消去。故有精确式
$$
  \mathcal L\left(
       \sin(P_e d_e\cdot\alpha)
         \prod_{f\in H_l\setminus\{e\}}\cos(P_f d_f\cdot\alpha)\right)
                     =2^{1-|H_l|}\mathcal L(S_h).                   \tag{3}
$$
特别可把正弦指定在原来的真键 $e$ 上。任意正整数 $r$，$\cos(rs)$ 与 $\sin(rs)/\sin s$ 都是 $\cos s$ 的多项式，次数至多 $r$，绝对系数和至多 $3^r$，由二阶递推即可。结合 (3) 得
$$
 |L(k,m)|\le e^{C(|H_l|+T_l)}
        \max_{\substack{k'=k\ {\rm 在}\ E\setminus H_l\\
                         \sum_{f\in H_l}k'_f\le T_l}}
                |L_e(k')|,\qquad
 T_l=C_0 l\left(|B_l|+k_*+\sum_{f\text{ 穿出 } B_l} k_f\right) ,        \tag{4}
$$
其中 $C_0$ 取 (2) 的一个绝对常数。无需在内盒逐箭头改路，故 $d$ 的大小及 $m$ 没有进入右侧次数界。

## 选择半径及求和

写 $w_J(k)=\prod_f(2J_f)^{k_f}/k_f!$。由[双角平方](hinge.md#两种荷)，增项前后的配分记为 $Z,Z_t$，则
$$
  \frac{Z_t^2}2\partial_t c_t(q)
      =\sum_{k,m}w_J(k)\frac{(2t)^m}{m!} L(k,m)^2,\qquad
  \frac{Z^2}2\partial_{J_e}c_A(q)
      =\sum_{k'}w_J(k') L_e(k')^2 .                                  \tag{5}
$$
取很小的固定 $\delta>0$，再取足够大的固定 $L\ge l_0$，使 $\sum_{l=l_0}^L l^{-1}\ge C_0/\delta$。$S$ 表与 $B_L$ 相接的所有键。对整数 $M\ge2$，先取 $\sum_{f\in S}k_f+m\le M$。各层穿出键集互不相交，故可按 $S$ 上的重数选取半径 $l\in[l_0,L]$ 使
$$
              C_0 l\sum_{f\text{ 穿出 } B_l} k_f\le\delta M .
$$
因此在 (4) 中 $T_l\le\delta M+C_L$。这是将新增次数对 $M$ 的斜率取得任意小的一步。

对固定的 $S$ 外重数，用 (4) 的平方。其最大项所对应的 $k'$ 满足
$$
    \frac{w_J(k)(2t)^m/m!}{w_J(k')}
       \le \exp\big(\delta M\log M+C_\delta M\big).
$$
事实上 $H_l$ 外的真键权全部消去。分母中的各阶乘之积至多为 $\lfloor\delta M+C_L\rfloor!$，其余因子用 $a,B$ 即可。即使对每种 $S$ 上的输入都以 (5) 右式中固定 $S$ 外重数的**全部输出和**作上界，也只多乘 $(M+1)^{|S|+1}$。此数及 (4) 的指数因子可吸收到 $e^{C_\delta M}$ 中。再对 $S$ 外重数求和即得低次数部分的比较。

对高次数部分，固定 $S$ 上的重数和 $m$，有
$$
  \sum_{k|_{E\setminus S}}
            \left(\prod_{f\notin S}\frac{(2J_f)^{k_f}}{k_f!}\right)
                          L(k,m)^2\le Z_{E\setminus S}^2\le Z^2.
$$
确实把平方写成两份角积分，先求和得到正函数
$\exp(2\sum_{f\notin S}J_f C_f(\alpha)C_f(\gamma))$，其余全部因子模至多一。反变换到两份物理角即得首个上界，次式用加边单调性。对 $S$ 上和新增的局部总次数求尾和，得 $\sum_{j>M}[2B(|S|+1)]^j/j!\le \exp(-M\log M+C_\delta M)$。

因 $Z_t\ge e^{-B}Z$，两部分合起来给出
$$
  \partial_t c_t(q)\le
       e^{\delta M\log M+C_\delta M}\partial_{J_e}c_A(q)
                        +e^{-M\log M+C_\delta M}.                    \tag{6}
$$
若原导数为零，令 $M\to\infty$ 即可。否则当 $s=\partial_{J_e}c_A(q)$ 趋零时，取 $M\log M\sim\log(1/s)$，并固定 $0<\delta<\eta$，即得 (1)。$s$ 离零时用协方差有界。所有截断都只在固定的局部盒，未对任意远处的重数设限。

## 翻一条反射键

用[任意阶的归一](meeting.md#任意阶的归一)中的 $H_{n,A},r_{n,A}$，固定 $n\ge1$，记 $b_e(A)=J_e\partial_{J_e}\log H_{n,A}$。对满足本页两方格条件的 $e$，写 $A'=A\triangle\{e\}$，有
$$
 \boxed{\quad
      |r_{n,A'}-r_{n,A}|
         \le C_{\eta,n}\, H_{n,A}^{-\eta}\, b_e(A)^{1-\eta}.
       \quad}                                                       \tag{7}
$$
确实记 $H_-$ 为删键后的值，$H_+$ 为把两种符号各按原强度同时放入后的值，$H=H_{n,A}$。两种荷的各自分量都在相应的删键及双键值之间，故归一比例差至多 $(H_+-H_-)/H$。具体地，两向量为 $(u,v),(u',v')$ 时，分子 $|uv'-u'v|$ 至多 $(u'+v')(|u-u'|+|v-v'|)$。由[整键删除 (1)](hinge.md#两种荷)有 $H-H_-\le C H b_e(A)$，而 (1) 对两种荷相加再积分给 $H_+-H\le C (H b_e(A))^{1-\eta}$。因 $Hb_e(A)$ 有固定上界即得 (7)。

若要估反号以后的键导数，在 (5) 的增项图中只保留原符号键次数为零的项，由配分变化有界可得
$$
       J_e\partial_{J_e} H_{n,A'}\le C_{\eta,n}
                       (H_{n,A} b_e(A))^{1-\eta}.                   \tag{8}
$$

## 温带内的求和

取 $Q_{AR}$ 自由盒，$A$ 在盒倍率中表示固定大整数，反号表以下另写 $D$。$x=0,y=4R e_1$，强度全为 $\beta$。设 $\beta_\chi<\beta_c$，在其中取任一内闭区间 $I$。固定局部半径 $l_0$，记 $E_*(D)$ 为一端点的 $l_0$ 盒中有两块不共点奇方格的所有键。对每个与 $\beta$ 无关的 $D$ 及任意 $\epsilon>0$，一致有
$$
 \boxed{\quad
     \int_I\sum_{e\in E_*(D)}
          \left(|r_{n,D\triangle\{e\}}-r_{n,D}|
                   + b_e(D\triangle\{e\})\right)\,d\log\beta
                                   \le C_{\epsilon,n,I,l_0} R^\epsilon .
        \quad}                                                      \tag{9}
$$
这是在同一个起始背景上，对所有上述键**分别试翻**。

由 (1) 所用的[高荷下界](meeting.md#任意阶的归一)和[强段幂下界](onset.md#每次把子层数加倍)，在 $I$ 上 $H_{n,D}\ge R^{-C_n}$ 一致于所有 $D$，且 $\int_I\sum_e b_e(D)\,d\log\beta\le C_n\log(2R)$。对 (7) 用 Hölder，所得上界为 $C R^{(C_n+3)\eta}\log(2R)$。当 $b_e(D)\le e^{-2B}/2$ 时，删键后仍保留至少一半 $H_{n,D}$，故 (8) 除以 $H_{n,D\triangle\{e\}}$ 后同样估计。

余下键的个数至多 $C\sum_e b_e(D)$，对每一条有 $b_e(D\triangle\{e\})\le C_n\log(2R)$。为见此，将双荷向量的和乘回真空配分，所得关于所有强度的幂级数系数非负。按其项取样时，$e$ 的次数均值至少为该对数导数 $b_e$，而 $2^{\text{次数}}$ 的均值为只将该键加倍后的未归一量比值。后者至多 $2e^B/H_{n,D\triangle\{e\}}\le C R^{C_n}$，由角积分直接比较。用 Jensen 即得。最后取充分小的 $\eta$ 吸收两处幂及对数即得 (9)。

若原背景局部完全平衡，真实内图不能传送净总量为二的荷，(2) 的起始流未必存在。若只有一个反号键，删去它的一个端点会留下平衡图，构造消除局部部分反向的循环也可能失败。[一荷纯背景的相遇](meeting.md#三维中部)及[两处反号的双荷读数](../resample/cube.md#结论)说明对这些背景不能无条件使用 (9)。即使沿一条有挫折的长轮廓逐键移动，(9) 给的仍是固定表的求和，尚未控制每个时刻只翻位于当前轮廓附近的那一条键所产生的累计损失。
