# 固定半周扭转和纵向平移不变的稀疏子层

研究推导，待复核。续[纵向叠加](tower.md)。可把切口角固定为 $\pi$，保留配分比的固定正下界，并让纵向严格周期平移不变。关键是在左臂的另一处放一段较小的固定弱层，使半周扭转的**单位高度**配分费用小于任意预定负幂。扭转后的纵向转移仍有与普通图同阶的谱隙下界。最后按实际费用选一次周期。证明只对纵向取热力学极限。

## 周期图上的结论

假设三维最近邻零场 XY 有 $\beta_\chi<\beta<\beta_c$。固定 $\beta$，取[全格严格幂](../xy/endpoint.md#结论) $1<p<3/2$、$0<\alpha<2p-2$、任意大的固定 $A>6$。可取无界二进 $R$ 和整数 $R^A\le M\le R^{C_A}$。图为
$$
         \{(a,d): 2R\le\max(|a|,|d|)\le6R\}\times\mathbb Z/M\mathbb Z .
$$
横截面自由，纵坐标记作 $z$，每层使用相同键强。左臂 $a<0$ 的若干深度有不同强度，从该深度 $d$ 到 $d+1$ 的全部左臂穿键在 $I', I\setminus I', I_0$ 上强度分别为 $s,s_+,1/20$，其它键一律为 $\beta$。其中
$$
 \begin{gathered}
    I'\subset I\subset[-R,-R/2],\qquad I_0\subset[R/2,R],
    \qquad \sup_x|(I\cup I_0)\cap[x,x+l]|\le C(1+l)^\alpha,\\
        1/20<s<s_+<\beta,\qquad s,s_+\longrightarrow
                                    \sigma\in(1/20,\beta_\chi] .
 \end{gathered}
$$
相位只在左臂 $d=0$ 到 $1$ 的穿键为 $\pi$，即把这些键的作用变号。记真实两张角图的期望为 $\langle\cdot\rangle_0,\langle\cdot\rangle_\pi$。用 $\mathcal D$ 标记截面上一份 $I'$ 穿键，$D=\mathcal D\times\mathbb Z/M\mathbb Z$。对 $i,j\in D$ 写
$$
     C_i=\cos\nabla_i\theta,\qquad S=\sum_{i\in D}C_i,\qquad
     h_i=\langle C_i\rangle_0-\langle C_i\rangle_\pi,\qquad
     K_{ij}=\operatorname{Cov}_\pi(C_i,C_j)-\operatorname{Cov}_0(C_i,C_j).
$$
有固定 $\lambda>0$ 使
$$
 \boxed{\begin{aligned}
      &Z_\pi/Z_0=e^{-1+o(1)},\qquad h_i\ge0,\qquad
         \tfrac12 R^{-2\lambda}\le\sum_{i\in D}h_i\le2 R^{-\lambda},\\
      &\frac{\operatorname{Var}_\pi S-\operatorname{Var}_0 S}
                    {(\log R)\sum_{i\in D}h_i}\longrightarrow\infty .
 \end{aligned}}                                                     \tag{1}
$$
两张图的归一纵向转移均有至少 $cR^{-2}$ 的谱隙。可选一条 $e\in\mathcal D\times\{0\}$ 和 $U\subset D\setminus\{e\}$，使 $E=U\cup\{e\}$ 的最小键距趋于无穷，且
$$
 \boxed{\begin{aligned}
   &\sup_{i\in E}\sum_{j\ne i,\ j\in E}\ \sum_{x\in i,y\in j}G_{0,M}(x,y)^2=o(1),
                \qquad U\subset\{|z|\le C_A R^2\log R\},\\
   & h_e\ge R^{-C_A'},\qquad 0<h_f\le h_e,\quad K_{ef}>0\quad(f\in U),\\
   &\frac{\sum_{f\in U}K_{ef}}{h_e\log R}\longrightarrow\infty,\qquad
       \frac{\sum_{f\in U}(2\mathbb E_0N_f-\mathbb E_{\nu_e}k_f)}
                   {\log R}\longrightarrow\infty .
 \end{aligned}}                                                     \tag{2}
$$
$G_{0,M}$ 是**所用周期普通图**的点积，$|z|$ 取周期距离。最后使用[两份普通真空的单键改权](twist.md#两份普通真空上的改权)，$N_f$ 是单份两向总数，$k_f$ 为两份总和。

## 单位高度的上界

先沿 $z$ 用自由的 $m$ 层。截面上允许任意一段宽层横断左臂，全部键强至多为固定 $\beta$，横断段距切口至少一层。横断段用[递归分层](onset.md#每次把子层数加倍)的第 $l$ 级，其例外穿键同取 $u$。记从段的第一面到末面的无限横向行和为 $T_l(u)$。沿任一确定的纵向位置和横向位置切入时，段内点积也都不超过这个行和。用 $W$ 记整座自由柱的切口净数。则
$$
       \mathbb E W^2\le C m R^{10} T_l(u),\qquad
       \log(Z_0/Z_\pi)\le\tfrac{\pi^2}2\,\mathbb E W^2 .            \tag{3}
$$
末式为[任意相位的曲率界 (1)](../secondaxis/price.md#线长与局部改动)的第一步。首式保留 $m$ 的一次幂。

在真空物理流上逐点均匀配对入出半边，给定无向闭迹后各圈独立公平反向。因此 $\mathbb E W^2=\mathbb E\sum_\gamma w_\gamma^2$，$w_\gamma$ 为单圈绕数。对非零绕数闭迹，其平方至多为圈上切口步的有序对数，包括重复同一步。每条这样的圈都至少有一次从横断段的一端进入并从另一端走出。再标出相应的进入、走出步，两步间全在段内，且不含切口步。

拿掉第一枚切口步打开闭迹，按[指定步之间的受限段 (4)](stack.md#一段普通开迹限制在子图的代价)估计。若两次选到同一切口步，总标记数为三，否则为四。固定这些步的环形次序及方向，段内部分付 $T_l(u)$。其它每一段的权都至多为
$\exp(-c |z_i-z_{i+1}|/R^2)$，因可将普通图放大到全强、厚度 $12R+1$ 的无限自由层，再用[自由薄层 (1)](../xy/slab.md#结论)。标记步本身均不改变纵坐标。删去段内那一项后，其余相邻标记构成树。故对 $q\le4$ 枚标记的纵坐标求和至多付 $m(CR^2)^{q-1}$，截面位置至多 $(CR)^q$ 种。步的强度有界，次序和方向的个数有固定上界，得到 (3)。

## 两处横断段

取[单个稀疏子层](onset.md#每个零点右侧都有幂次下界)的构造。$W_l=W_0 A_0^l,\ \delta=\log_{A_0}2<\alpha$，$k$ 偶，$R=W_k^4$。在左臂 $d$ 接近 $-3R/4$ 处放第 $k$ 级层，其例外集为 $I$。在 $d$ 接近 $3R/4$ 处另放第 $j$ 级层，例外集 $I_0$ 固定用 $s_0=1/20$，其中
$$
            B_A\log R\le 2^j<2 B_A\log R .
$$
$B_A$ 是充分大的固定常数。$W_j$ 只是对数的固定幂，故两段可放下，深度计数界也成立。

每层内的角权各分一半给上下，普通与半周扭转的单步纵向转移分别记为 $T_0,T_\pi$，不再用 $T_l(u)$ 指转移。记首值为 $\Lambda_0,\Lambda_\pi$，并置
$$
             P=\log(\Lambda_0/\Lambda_\pi)
                 =\lim_{m\to\infty} m^{-1}\log(Z_0/Z_\pi).
$$
极限可用纵向自由端或周期端，因为两核连续、逐点严格正，算子正半定且迹类。正半定由纵键核的正 Fourier 系数即得。首值简单，关于正参数局部实解析。$P$ 随各真键强度不减，由有限图的相位比较传极限。

对固定的第 $j$ 级层，$T_j(s_0)\le W_j^C e^{-2^j\tau(s_0)}$ 且 $\tau(s_0)>0$，所以选大 $B_A$ 后，(3) 对所有其余参数给
$$
                          0\le P\le R^{-A-2}.                       \tag{4}
$$
若第 $k$ 级层的例外键同取 $u\ge\sigma$，还有
$$
                                P\ge R^{-C_A}.                      \tag{5}
$$
确实在[增广角的指定绕数构造](tower.md#将子层穿越变成指定整数绕数)中将第 $j$ 级层也单列为一段。其无限层同轴首末点积由[分层 (4)、(6)](onset.md#每个零点右侧都有幂次下界)至少为 $W_j^{-C}\exp(-2^j\tau(s_0))\ge R^{-C_A'}$。截在横向半径 $R/2$ 内只损失 $CRW_j\exp(-c R/W_j^2)$，仍保留固定逆幂。故高度 $2R+1$ 的自由方环有 $\Pr(W=1)\ge R^{-C_A''}$。纵向删键留出互不共点的这些方环，半周费用逐份相加，除以高度得 (5)。

另取任一第 $k/2$ 级子层，将它的例外键降到固定 $1/20<u_-<\sigma$。对该段用 (3)，则无论其它键取何值，只要不超过 $\beta$，都有
$$
                 P\le C R^{10}W_{k/2}^C e^{-2^{k/2}\tau(u_-)} .     \tag{6}
$$
这里 $P$ 始终严格正，因为单独保留逐层绕孔的正强度平面圈即可。

## 扭转后的纵向谱隙

对 $T_0$ 首值归一后，除首值外谱至多为 $1-\gamma$，可取 $\gamma=c_\beta R^{-2}$。说明对任意正的不齐次层内键也成立。在普通无限长柱的两层上，相距 $l$ 时，固定的两组中性 Fourier 单项式的协方差至多 $C_F\exp(-c_\beta l/R^2)$。用[不同位置的矩 (4)](global.md#不同位置的矩)的逐腿交换证明即可，允许任意固定数目的腿，每个跨组点积用自由薄层上界。若各组不都中性而总和中性，则普通配对上界中至少有一对跨组，仍有同一指数。总和不中性时该矩为零。故任一截面三角多项式的中心化转移二点都有此界。截面固定后，以普通正首向量乘这些多项式所得测试向量稠密，转移正半定，因而整个正交补有上述谱隙。常数 $C_F$ 不必对截面一致。

用截面角的 Fourier 正交基，置 $U=T_0/\Lambda_0,\ V=T_\pi/\Lambda_0$，此时矩阵实对称，
$$
                    U_{xy}\ge0,\qquad |V_{xy}|\le U_{xy}.
$$
事实上把两侧半层及中间纵向核分别 Fourier 展开，只因 $\pi$ 的键多出奇偶号。令 $\psi\ge0$ 为 $U$ 的单位首向量。存在绝对 $\eta>0$，使 $V$ 在 $(1-\eta\gamma,1]$ 的谱空间至多一维。否则取两个实正交单位向量 $v,w$ 在其中。对该空间内每个实单位向量 $x$，
$$
     1-\eta\gamma<\langle x,Vx\rangle
         \le\langle |x|,U|x|\rangle
         \le1-\gamma(1-\langle |x|,\psi\rangle^2).
$$
故 $\||x|-\psi\|_2\le\sqrt{2\eta}$。一方面 $\sum_i |v_i w_i|\ge1-4\eta$。另一方面对 $x_\pm=(v\pm w)/\sqrt2$，
$$
   \sum_i |v_i w_i|
       =\tfrac12\sum_i |x_{+,i}^2-x_{-,i}^2|\le2\sqrt{2\eta}.
$$
取 $\eta=1/64$ 即矛盾。由 (4)，$V$ 首值 $e^{-P}$ 大于 $1-\eta\gamma/2$。于是按自身首值归一后，扭转转移的谱隙也至少为 $c'_\beta R^{-2}$。

## 选择强度和纵向周期

在 $[\sigma,\sigma+\epsilon_k]$ 对全部 $I$ 的共同强度积分 $\partial_u\log P$，由 (4)、(5) 预算至多 $C_A\log R$。取 $\epsilon_k\downarrow0$ 充分慢，使 $\epsilon_k\ge1/k$ 且 $u_-=\sigma-\epsilon_k$ 时 (6) 仍低于 $R^{-2C_A-4}$。正如[只调较小子层](onset.md#只调一个较小的子层)，可找 $s_+>\sigma$ 和一份第 $k/2$ 级子层，其例外穿键在每截面的集合为 $\mathcal D$，使起点处
$$
           \partial_{\mathcal D}P/P\le R^{-3\lambda},
                  \qquad \lambda=\delta/40 .
$$
$\partial_{\mathcal D}$ 对这一批整列的共同强度求导。降至 $u_-$ 时 $P$ 小于起点值的一半。对 $\partial_{\mathcal D}P$ 除以固定起点值取 $R^{-2\lambda},R^{-\lambda}$ 两个门槛，在从较小门槛到首次较大门槛之间对 $\log\partial_{\mathcal D}P$ 用中值定理，得到所需的 $s$。此时 $P$ 为起点值乘 $1+O(R^{-\lambda})$，且
$$
              -\partial_{\mathcal D}^2 P
                 \ge\frac{\lambda\log R}{2\epsilon_k}
                                        \partial_{\mathcal D}P .     \tag{7}
$$

固定上述参数后取 $M=\lfloor 1/P\rfloor$，由 (4)、(5) 及起点比较，增大 $C_A$ 即有要求的上下界。对两种转移各以首值归一写作 $T$，其首投影为 $\Pi$。由粗略核上界和常数函数测试首值，$\operatorname{Tr} T\le e^{CR^2}$。于是
$$
                \|T^l-\Pi\|_1\le e^{CR^2-c(l-1)/R^2},\qquad l\ge1
$$
其中取迹范数。因而 $Z_\pi/Z_0=e^{-MP}(1+o(1))$。同样，在周期上的两个层内有界读数，纵距 $|z|\le M/2$，将中间较长的一段用首投影代替，期望与无限柱之差至多 $C e^{CR^2-cM/R^2}$ 乘两个上确界。特别在两图中
$$
  |\operatorname{Cov}(C_{i,0},C_{j,z})|
            \le C e^{-c|z|/R^2}+C e^{CR^2-cM/R^2}.                  \tag{8}
$$
普通周期点积与无限柱点积也有同样的小误差。后者至多是全格 $\beta$ 的点积，因此对周期距离保留严格幂。

每个层内能量差的无限柱均值是 $P$ 对该列的强度导数。两张图的截面总能量协方差沿 $z\in\mathbb Z$ 求和的差给 $-\partial_{\mathcal D}^2 P$。具体可对周期配分对数分别求一、二阶导数再除以周期，利用 (8) 送极限。固定 $R$ 后首值简单，参数邻域的谱隙一致，均值和协方差和一致收敛，故导数确为上式的导数。回到选定的 $M$，(8) 和首投影误差乘任意固定 $R$ 幂仍比任何负幂小。由 (7) 得 (1)。

最后，$|z|\ge C_A'R^2\log R$ 的 (8) 尾和即使对 $D^2$ 全部相加，也可由选大常数压到 $R^{-10}$ 以下。其余项按[单键选择与改权](twist.md#从小均值差读出方差差额)，取 $m=\lceil\epsilon_k^{-1/6}\rceil$ 的间距。舍去 $h_e<R^{-C_A'}$ 接收者的损失可由增大 $C_A'$ 吸收，因 $|D|\le C M R^2$。按二点入选率取期望和按接收者加权，两个比值均至少 $c\epsilon_k^{-1/2}$。把整组沿纵向平移使 $e$ 处于零层。入选数在半径 $r\ge m$ 盒内至多 $C(r/m)^2(1+r)^\delta$，结合周期点积的严格幂给 (2) 首式。这就得到了保留纵向平移的判据。谱隙控制了纵距远尾，仍未控制 $R^2\log R$ 以内的总亏量。
