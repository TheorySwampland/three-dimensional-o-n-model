# 一张坐标割面的正反向方差

**研究推导，待复核。** 三维临界自由 XY，取 W。对角型用[直周期](straight.md)的等耦合图，只固定时间绕数一。把[全图的方向差](forward.md#同键项与异键项)化到同一张坐标割面，方差中的边全部平行。长宽比可以随横宽任意增长。

## 结论

取 $R$ 沿二幂，$K$ 是正整数。用[有向计数](turn.md#两个读数)的记号，
$$
     t=\beta_\chi/2,\qquad \nu=e_1+e_2,\qquad w=e_1-e_2,\qquad n=KR .
$$
周期为 $n\nu,Rw,R e_3$。在所有逐点平衡的有向重数表中只留
$$
       \Omega=n\nu+BR w+l_3 R e_3,\qquad B,l_3\in\mathbb Z ,
$$
按 $\prod_{x,u} t^{m_x(u)}/m_x(u)!$ 归一，记为 $E_{0,1}$。取
$$
 \begin{aligned}
      S&=\{x:x_1=0\bmod R\},& |S|&=2KR^2,\\
      M_+&=\sum_{x\in S}m_x(e_1),&
      M_-&=\sum_{x\in S}m_{x+e_1}(-e_1),\\
      M&=M_++M_-,& W_1&=M_+-M_- .
 \end{aligned}
$$
$S$ 在循环图中是一张坐标面，可用 $x_2\bmod 2KR,x_3\bmod R$ 标号。令
$$
       D_{R,K}=\operatorname{Var}_{0,1}M_+-\operatorname{Var}_{0,1}M_- .
$$
有精确等式和一致估计
$$
 \boxed{\begin{aligned}
       W_1&=K+B,\qquad E_{0,1} W_1=K,\\
       D_{R,K}&=\operatorname{Cov}_{0,1}(M,W_1)
                            =\frac1{2R}E_{0,1}[Y_D B],\\
       \frac R K D_{R,K}
              &=2t\, b_{R,K} L_D+O(\epsilon_R),\qquad
                      |b_{R,K}-1|\le C K e^{-cK}.
 \end{aligned}}                                                     \tag{1}
$$
最后一行对充分大的 $R$ 及所有 $K\ge K_0$ 成立，$\epsilon_R=\exp(-c'(\log R)^\delta)$，零投影时可取 $\epsilon_R=R^{-\eta}$。增大 $K_0$ 可使 $b_{R,K}\ge1/2$。所以对任意这样的 $K=K(R)$，严格正号等价于
$$
                          \limsup_R (R/K)D_{R,K}>0 .
$$

逐点平衡给第一轴每个余类割面上相同的净数，求和等于 $\Omega_1$，故 $R W_1=(K+B)R$。交换两轴保留概率并反转 $B$，故 $E_{0,1} B=0$。以 $N_i$ 表第 $i$ 轴的全图两向总数，由 $Y_D=N_1-N_2$ 和平移不变性，
$$
             E_{0,1}[Y_D B]=2E_{0,1}[N_1 B]=2R E_{0,1}[M B].
$$
这证明 (1) 的两行等式。

## 从平均错缝筛出直周期

此节暂用[全部错缝共同归一](holonomy.md#结论)的 $E$，有 $B=l+k/R$。用[零动量的热迹](dispersion.md#零横向动量的热迹)，写
$$
 \begin{aligned}
     H(\alpha)&=E e^{i\alpha B}
          =T_{R,K}(\alpha)/T_{R,K}(0),\\
     J(\alpha)&=\frac1{4tK}E[Y_D e^{i\alpha B}],\\
     F(\alpha)&=J(\alpha)-i\alpha L_D H(\alpha),\\
     \mathcal I_R&=(-R/2,R/2]\cap\mathbb Z,\qquad \alpha_j=2\pi j .
 \end{aligned}
$$
按 $R^{-1}\sum_{j\in\mathcal I_R}e^{i\alpha_j B}=\mathbf1_{\{k=0\}}$ 筛选并对插入求导，得
$$
 \begin{aligned}
    \frac{E_{0,1}[Y_D B]}{4tK}
        &=b_{R,K} L_D+\frac{\sum_j F'(\alpha_j)}
                                     {i\sum_j H(\alpha_j)},\\
    b_{R,K}&=1+\frac{\sum_j\alpha_j H'(\alpha_j)}
                                     {\sum_j H(\alpha_j)} .
 \end{aligned}                                                       \tag{2}
$$
分母 $\sum_j H(\alpha_j)$ 至少一，因为每项都是正算子热迹除以同一正数，且 $H(0)=1$。以下分别估计两个导数和。

### 平滑插入横向位移

对任意实 $\alpha$ 满足 $|\alpha|\le\pi R$，任意固定 $p\ge0$ 及 $K\ge2$ 有
$$
    |H'(\alpha)|\le C_p K(1+|\alpha|)^{-p}
                      e^{-c(K-2)\min(\alpha^2,1)} .                 \tag{3}
$$
令 $\tau=x\cdot\nu/2$ 为时间坐标，把每条边的时间取在中点。取 $g\in C_c^\infty(0,1)$ 非负非零，除以它在 $(h+1/2)/(2R)$，$0\le h<2R$ 处的平均值，得 $g_R$。置
$$
     B_g=\frac1{2R}\sum_{x,u:\,0<\tau_{x,u}<R}
                  g_R(\tau_{x,u}/R)(w\cdot u)m_x(u).
$$
$\tau_{x,u}$ 按 $n$ 取余。每个 $k$ 上，平移 $e_1$ 保留概率和相位 $e^{i\alpha B}$，把一道半步移到下一道。层内边的 $w\cdot u$ 为零。故有精确替换
$$
          H'(\alpha)=K E[i B_g e^{i\alpha B}]
             = K\frac{\operatorname{Tr}(C_{\alpha,g} A_R(\alpha)^{K-1})}
                              {T_{R,K}(0)} .
$$
这里 $A_R(\alpha)=e^{R E_*}\Pi P_\alpha^R$，$C_{\alpha,g}$ 是在一块 $R$ 步板中插入 $i B_g$ 后再作相同归一及两端投影的算子。板内的横向平移和总荷对称都保留。

有 $\|C_{\alpha,g}\|\le C$。在层角 Fourier 基暂去两端投影，取平方和。在每个矩阵元内逐项去掉实相位、以 $|B_g|$ 代 $iB_g$，反转一份板的时间和箭头并拼合。按[双板平方和](branch.md#整个复盘只付格长的固定幂)，上界为
$$
        e^{2R E_*}\operatorname{Tr}P^{2R}
                       E^{\rm per}[|B_g||\widetilde B_g|] ,
$$
其中 $E^{\rm per}$ 不限绕数，$\widetilde B_g$ 在第二份板读反射后的测试。前两个因子一致有界。两测试按正、反向计数之差读取，模为 $O(1/R)$，一次格差 $O(1/R^2)$，拼缝附近为零。由该文 (6) 无跳情形及 Cauchy–Schwarz，所需期望有常数界。恢复投影不增加范数。由 $A_R(\alpha)\ge0$ 和[带权热迹 (4)](dispersion.md#零横向动量的热迹)，剩下的幂的迹至多 $C_p(1+|\alpha|)^{-p}e^{-c(K-2)\min(\alpha^2,1)}$，即得 (3)。取 $p=3$ 给
$$
             \sum_j |\alpha_j H'(\alpha_j)|\le CK e^{-cK}.          \tag{4}
$$

### 误差在全部整数频率的导数

用[一次零点 (3) 后的估计](passage.md#保留误差的一次零点)，对 $K\ge3$，
$$
 \begin{aligned}
     |F(\alpha)|&\le C|\alpha|\epsilon_R
                                    &&(|\alpha|\le1),\\
     |F(\alpha)|&\le C(1+|\alpha|)^{-4}\epsilon_R e^{-cK}
                                    &&(1\le|\alpha|\le\pi R).
 \end{aligned}
$$
第一式给 $|F'(0)|\le C\epsilon_R$。对 $j\ne0$，把第二式用于以 $\alpha_j$ 为端点、向零延伸一单位的闭区间 $I_j$。在 $|\alpha-\alpha_j|\le4$ 的复盘有
$$
                        |F(\alpha)|\le R^{C K}.
$$
确实按[插入板的迹式](passage.md#保留误差的一次零点)及解析延拓，
$$
               F(\alpha)=\operatorname{Tr}(D_R(\alpha)
                                 A_R(\alpha)^{K-1})/T_{R,K}(0),
$$
其中此处 $D_R(\alpha)$ 表[一次插入的误差板](branch.md#平直偏移的解析估计)。各板的 Hilbert–Schmidt 范数至多 $R^C$，因为双板平方和中去掉的实相位大小无关，虚部至多四，额外显式因子 $|\alpha|$ 至多 $\pi R+4$。取两块作 Hilbert–Schmidt 界，余下取算子范数即可。

在 $\alpha_j$ 截 Taylor 级数至 $\lceil C_0 K\log R\rceil$ 次。取 $C_0$ 充分大，函数和一阶导数在 $I_j$ 的截断误差都至多 $R^{-10K}$。对该多项式在 $I_j$ 用 Markov 导数界，得到
$$
      |F'(\alpha_j)|\le C(K\log R)^2
                \left((1+|j|)^{-4}\epsilon_R e^{-cK}+R^{-10K}\right).
$$
该论证也适用端点 $\alpha_j=\pi R$。减小 $\epsilon_R$ 中的指数常数后，
$$
                         \sum_j|F'(\alpha_j)|\le C\epsilon_R .      \tag{5}
$$
(2)、(4)、(5) 给出 (1)。

## 割面上的局部和

仍取直周期及 $E_{0,1}$。对正向键置
$$
    C_i(x)=\cos(\theta_{x+e_i}-\theta_x),\qquad
    j_i(x)=\beta\sin(\theta_{x+e_i}-\theta_x),\quad \beta=\beta_\chi .
$$
以 $\tau_i$ 表正向格移。在原点的小方格取
$$
       X_*=\tfrac12\big((1+\tau_2)C_1-(1+\tau_1)C_2\big),\qquad
       J_*=\tfrac12(1+\tau_2)j_1 .
$$
这是[完整方格的对角型差](wall.md#单面元和方格边)与两条穿面流的平均。定义 $X^\#$ 和 $J^\#$，将 $X_*$ 中各 $C_i(x)$ 换成两方向重数之和，将 $J_*$ 中各 $j_1(x)$ 换成正向重数减反向重数。只取位置 $y=m e_2+z e_3$，其中 $m,z$ 在有限图上分别模 $2KR,R$，选绝对值最小的代表。置
$$
 \begin{aligned}
    d_{R,K}(m,z)
       &=2R^2\underset{\sigma,\rho=\pm1}{\operatorname{Av}}\,
               E_{0,1}\!\left[X^\#(0)J^\#(\sigma m e_2+\rho z e_3)\right],\\
    d(m,z)
       &=c(m,z)+\beta\Lambda_1\big(X_*(0)J_*(y)\big),\\
    c(m,z)&=\mathbf1_{\{z=0\}}\left(
                \tfrac12\mathbf1_{\{m=0\}}+
                \tfrac14\mathbf1_{\{|m|=1\}}\right).
 \end{aligned}                                                       \tag{6}
$$
$d$ 在全格定义，$\Lambda_1$ 是[正向键单位的角流泛函](length.md#单分量的有号泛函)。两份核均关于两个坐标分别偶。在各自的平面上有
$$
       \sum_{m,z} d_{R,K}(m,z)=\frac2K D_{R,K},\qquad
       \sum_{m,z} d(m,z)=0,\qquad
       \sum_{m,z}|d(m,z)|<\infty .                                   \tag{7}
$$

写 $p(m)=\sum_z d(m,z)$。则
$$
 \boxed{\begin{aligned}
             h^2 p(h)&\longrightarrow -\beta L_D/\pi,\\
             h\sum_{|m|\le h}p(m)&\longrightarrow 2\beta L_D/\pi,\\
             \frac1q\sum_m p(m)\cos(qm)&\longrightarrow\beta L_D .
 \end{aligned}}                                                      \tag{8}
$$
首两行取整数 $h\to\infty$，末行取实数 $q\downarrow0$。把 $p$ 换成有限图上的 $p_{R,K}(m)=\sum_z d_{R,K}(m,z)$ 时，首两行只需 $1\ll h\ll R$，末行只需 $R^{-1}\ll q\ll1$，$K\ge K_0$ 可任取。这里 $\ll$ 表两者之比趋零。若 $L_D=0$，首两行均为 $O(h^{-\eta})$，末行为 $O(q^\eta)$，包括有限图版本。

### 从方格计数到全格核

将 $J^\#$ 在整面求和得 $W_1$。全图平移 $X^\#$ 求和得 $Y_D$，且 $W_1$ 逐表平移不变。因此 (6) 第一式求和得
$$
        \frac{2R^2}{2nR^2}E_{0,1}[Y_D W_1]
               =\frac1n E_{0,1}[Y_D B]=\frac2K D_{R,K}.
$$
在每个位置分别标记两份有向副本。若两标记落到同一副本，只有第一轴的同向两枚可以发生。每个共用的第一轴边给正向减反向的均值，即 $K/|S|=1/(2R^2)$。方格中每对共用边的权为 $1/4$，给出 (6) 的 $c$。其余用[标记的换元](turn.md#绕数的选择)，每个 $C_i$ 给 $\beta C_i$，每个重数差给 $-i j_1$。所以
$$
       d_{R,K}(m,z)=c(m,z)-2i R^2\beta
           \underset{\sigma,\rho}{\operatorname{Av}}\,
                \langle X_*(0)J_*(\sigma m e_2+\rho z e_3)\rangle_{0,1}.
                                                                    \tag{9}
$$
角括号表在总荷一、全部横向动量的归一柱迹中插入，指定荷的时间缝取在支撑外。特别有 $-2i R^2\langle j_1(0)\rangle_{0,1}=1$。

置 $r=1+\sqrt{m^2+z^2}$。有充分小的固定 $\kappa>0$ 和 $0<\eta<1$ 使
$$
 \begin{aligned}
      |d(m,z)|&\le Cr^{-3},\\
      |d_{R,K}(m,z)-d(m,z)|&\le Cr^{-3}(r/R)^\eta
                                                &&(r\le\kappa R),\\
      |d_{R,K}(m,z)|&\le C R^{-3}e^{-c|m|/R}
                                                &&(r>\kappa R).
 \end{aligned}                                                       \tag{10}
$$
零投影时首两行右侧可再乘 $r^{-\eta}$，末行再乘 $R^{-\eta}$，允许减小 $\eta$。

先说明迹归一。对每个固定 $b>0$，
$$
      1\le \sum_a e^{-l(E_a-E_*)}\le C_b\qquad (l\ge bR)
$$
在全部单位荷态上成立。上界只需保留 $\lceil bR\rceil$ 步，用 $R E_*\le C$ 和[全空间热迹上界](holonomy.md#有偏移的板)。故对角矩阵元的 $e^{b'R E_a}$ 费用可在 $l\ge 2b'R$ 的归一迹中一致支付。

对全格的 $Y=X_*(0)J_*(y)$，按[三点估计](torque.md#球面上的远端)在半径 $s=\lceil 32r\rceil$ 有 $m_s(Y)\le Cr^{-5}$，其中 $m_s$ 是[自由壁预测](../xy-cft/stress/gate.md)。确实 $X_*$ 有三次预测，零系数时有严格余幂，$J_*$ 有二次预测，用两盒切边即可。由[流投影 (5)](length.md#单分量的有号泛函)，$|\Lambda_1(Y)|\le Cr^{-3}$，即 (10) 首行。

在 (9) 中先平均四个切向反号，再整体作 $(1+\tau_1^{-1})(1+\tau_2^{-1})/4$ 的平移平均，柱迹不变。所得 $Y^\circ$ 关于第一轴反射奇，其余两轴各偶，因为方格心在 $(e_1+e_2)/2$，两条流的平均也以该点的平移为中心。它的 $\Lambda_1$ 值等于原 $Y$ 的值。令 $j_1^\circ=(1+\tau_1^{-1})j_1/2$，对固定小 $b>0$ 用同一投影的余幂得
$$
      m_{\lfloor bR\rfloor}\big(Y^\circ-\Lambda_1(Y)j_1^\circ\big)
                      \le C R^{-2} r^{-3}(r/R)^\eta ,
$$
取 $\kappa$ 使 $s$ 和支撑都留有固定余量。用[两个开放端 (3)–(4)](section.md#两个开放端)及[同时删边](../xy-cft/screen/period.md)将预测界移到矩阵元，端点费用为 $C e^{b'R E_a}$，$b'$ 可取固定小常数。取归一迹后用 (9) 中的单键等式，得 (10) 第二行。

在 $r>\kappa R,\ |m|\le a R$ 且 $a>0$ 足够小时，两支撑在第三轴分开至少 $cR$。用两只互离盒作预测，由相同的开端和删边论证，(9) 中角括号至多 $CR^{-5}$。在 $|m|>aR$ 时，沿时间把两份插入隔开 $s=|m|/2+O(1)$ 整步，余下 $n-s$ 步。固定的半步偏移留在局部板内。$|m|\le KR$，故两段均至少 $c_a |m|$。取转移与交换两轴的反射 $M$ 的总荷一共同本征基。$X_*$ 严格反转，故其两端至少有一个 $M$ 奇态。按开端估计
$$
     |\langle X_*\rangle_{uv}\langle J_*\rangle_{vu}|
                     \le C R^{-5} e^{b'R(E_u+E_v)}
$$
其中 $b'$ 可任取固定小常数，$X_*$ 留在原点，$J_*$ 的横移不影响界。按 $e^{-s(E_u-E_*)-(n-s)(E_v-E_*)}$ 求和，用[单位荷的镜奇隙 (2)](branch.md#时间转移的镜奇部分)在奇态所在段的半份给 $e^{-c|m|/R}$，其余用热迹界。代回 (9) 得 (10) 末行。零投影时以上各步都保留 $X_*$ 的余幂。

(10) 的末行求和为 $O(1/R)$。固定 $K\ge K_0$，将 (7) 的有限和送 $R\to\infty$，由 (1)、(10) 及绝对收敛得 $\sum d=0$。

### 消去额外三点系数

记 $l=|y|$，$v=m/l$。在[三点标准图 (3)](joint.md#两枚流和一枚应力)取两流都沿第一轴，$A=e_1e_1^t-e_2e_2^t$，位置方向为 $y/l$。由[远端极限 (2)](torque.md#球面上的远端)，用方格与两条流的相同分离极限，有
$$
   l^3 d(m,z)= -\frac{\beta L_D}{C_J}
      \left[\lambda(2-3v^2)+\frac{3C_J}{4\pi}v^2\right]+o(1)
$$
对方向一致。取 $m=h$，变元 $u=z/h$。$(1+u^2)^{-3/2}$ 和 $(1+u^2)^{-5/2}$ 的全线积分分别是 $2,4/3$，故 $\lambda$ 的系数积分为零。由 (10) 控制 Riemann 和的尾即得 (8) 首行。用 (7) 改取 $|m|>h$ 的负和得次行。末行先将余弦换为 $\cos(qm)-1$，再用
$\int_{\mathbb R}(1-\cos u)u^{-2}\,du=\pi$ 作同一计算。

说明有限图的误差。在首行，(10) 第二行对 $z$ 求和乘 $h^2$ 至多 $C(h/R)^\eta$，两图 $r>\kappa R$ 的尾至多 $C(h/R)^2$。在次行，先用 (1)、(7) 换成外段负和，费用 $O(h/R)$。再用 (10) 得误差 $O((h/R)^\eta)$。末行扣去常数项及去掉 $r>\kappa R$ 的费用为 $O(1/(qR))$，内段按
$$
       C(qR^\eta)^{-1}\sum_{j\ge1} j^{-2+\eta}
                                     \min(1,q^2 j^2)
             \le C'(qR)^{-\eta}
$$
估计。零系数时直接用 (10) 的加强给两图 $|p(m)|,|p_{R,K}(m)|\le C(1+|m|)^{-2-\eta}$，有限图长时尾用指数吸收任意固定幂。再用 (1)、(7) 中总和的余幂即可。这些公式没有判定 (8) 中带号和的正负。
