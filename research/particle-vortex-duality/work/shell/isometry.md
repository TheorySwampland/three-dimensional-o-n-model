# 单个局部等距元的精确荷与最优能量

**条件定理，研究推导待复核。** 取[平面方形](channel.md)的三项假设和原磁代数，内部角作用 $\beta_\theta$。在空间边长 $W$、时间范围 $(-s,s)$ 的开盒中，令 $E_q^{\rm iso}(W,s)$ 是
$$
      \|H^{1/2}V\Omega\|^2,\qquad
      V^*V=1,\qquad \beta_\theta(V)=e^{\mathrm i q\theta} V
$$
在单个局部等距元上的下确界。则
$$
 \boxed{\begin{gathered}
       \frac{a_*|q|^{3/2}}{W+2s}\le E_q^{\rm iso}(W,s)<\infty
                                        \qquad(q\in\mathbb Z),\\
       \limsup_{|q|\to\infty}\frac{W E_q^{\rm iso}(W,s)}{|q|^{3/2}}
                              \le a_* \qquad(s>0).
 \end{gathered}}                                                    \tag{1}
$$
因此时间半宽充分慢地趋零时仍可取到同一首项。等距元在真空产生纯向量，精确位于指定整数荷，整个盒代数的交换子上保持真空态。未断言它是酉，也未给等距元在整个 Hilbert 空间的有界能量导数。

先用时空共同伸缩取 $W=1$，写 $P=|q|^{3/2}$。从[成功率趋一的局部收缩](success.md)起步。在一列更小的辅助双锥中，每次只修补上一枚收缩在真空上的剩余缺额。证明需要同时跟踪缺额和时间正则性。

## 两种分离幂

用[类空估计](integer.md#类空处分离的有界测试)的几何。$F$ 在半径 $r$ 双锥，$X$ 有界，$F$ 的平面时间平移在 $|t|<R$ 内与 $X$ 对易，$R>4r$。若 $F$ 有非零荷 $q$，
$$
             |\omega(F X)|\le 2 (4r/R)^{L_{|q|}}\|F\|\|X\|.        \tag{2}
$$
若 $F$ 中性自伴，$X$ 自伴，置 $d=2\Delta>1$，则
$$
       |\omega(F^\circ X^\circ)|
                    \le (4r/R)^d \sigma_F\sigma_X .                 \tag{3}
$$
这里 $F^\circ=F-\omega(F)$，$\sigma_F=\|F^\circ\Omega\|$。在 (2) 用实部、虚部的径向谱底均至少 $L_{|q|}$，在 (3) 用[去真空后的偶层](../../../ising-to-o-n/work/xy-cft/stress/fusion.md#只假定共形子列时)。由[四分之一转动 (1)](../radial/quarter.md#结论)，把两类谱底记为 $\lambda$，在 $u>r$ 时相应的 $e^{-uH}$ 作用到自伴中心化向量上的范数至多为原范数乘 $(r/u)^\lambda$。更小的 $u$ 时也成立。

具体在 (2) 拼合上半平面的 $\omega(F e^{\mathrm i zH}X)$ 和下半平面的 $\omega(X e^{-\mathrm i zH}F)$，上下分别将衰减放到 $F^*\Omega$ 和 $F\Omega$ 上，实虚部求和付二。(3) 中两因子均中心化。对模的**对数**在半径 $R/2$ 的圆上取平均，因 $-\log|\sin t|$ 的圆周均值为 $\log2$，由次调和性得 (2)–(3)。特别是 (2) 的常数没有随荷另行增大。

## 一次局部修补

在前面已用的区域中给定有荷 $q$ 的收缩 $C$，对平面时间按范数可微。设
$$
     B=1-C^*C,\qquad \omega(B)\le z,\qquad
     J(C,z)=\|HC\Omega\|+\|HB\Omega\|
                            +\sqrt z\,\|[H,C]\| .
$$
$z$ 是缺额上界。另有半径 $r$ 的小双锥，其在 $|t|<R$ 移动后仍与原区域类空。令 $\mathcal N$ 为同时包含原区域和新双锥全部这些短移的开集代数。新双锥内有荷 $q$ 收缩 $F$。置
$$
                  A=C(1+B)^{1/2},\qquad
                  \psi=A\Omega+F B\Omega .
$$
注意 $A^*A+B^2=1$。对 $Y\in\mathcal N'$，交叉项 $\omega(F A^* B Y)$ 由 (2) 以 $2(4r/R)^{L_{|q|}}\|Y\|$ 控制，另一项亦同。对 $Y\ge0$，两份对角项之和至多 $\omega(Y)$。在 $Y=1$ 时损失为 $\omega((1-F^*F)B^2)$。按 (3)，$B^4\le B$，于是
$$
 \begin{aligned}
   \|(\omega_\psi-\omega)_+|_{\mathcal N'}\|&\le
                          4(4r/R)^{L_{|q|}},\\
   1-\|\psi\|^2&\le (1-\|F\Omega\|^2)z
                +(4r/R)^d\sqrt z+4(4r/R)^{L_{|q|}} .                \tag{4}
 \end{aligned}
$$
第一行表示先限到 $\mathcal N'$ 再取 Jordan 正部。对角项只需要上盖，故 $\mathcal N'$ 上的小误差只付高荷幂。

另外有绝对常数 $C_0$ 使
$$
     \|\psi-C\Omega\|\le2\sqrt z,\qquad
     \|H\psi\|\le C_0 J(C,z)+\sqrt z\,\|[H,F]\| .                    \tag{5}
$$
确实 $A-C=Cg(B)B$，$g(t)=(1+\sqrt{1+t})^{-1}$。由包围 $[0,1]$ 的固定围道，$[H,Cg(B)]$ 的范数至多 $C_0\|[H,C]\|$，再用乘法法则即可。

## 恢复收缩并保留导数估计

设 (4) 第一行至多 $\tau$，第二行也至多 $\tau$。则有同荷收缩 $T\in\mathcal N$ 使
$$
                \|T\Omega-\psi\|\le\sqrt\tau,\qquad
                1-\|T\Omega\|^2\le 8\tau .                         \tag{6}
$$
按[局部收缩的构造](success.md#回到单一局部收缩)，取正部的一份实现 $(\pi,\zeta)$。将 $(Y\Omega,\pi(Y)\zeta)$ 映到 $Y\psi$ 的交织收缩记为 $S$。$\|\zeta\|^2\le\tau$，$w=(\Omega,\zeta)$，故
$$
       \|(1-S^*S)^{1/2}w\|^2=1+\|\zeta\|^2-\|\psi\|^2\le2\tau .
$$
把 $w$ 换成 $(\Omega,0)$，左边平方根至多增加 $\sqrt\tau$。于是限制第一分量得到的收缩真空缺额至多 $(1+\sqrt2)^2\tau$。再投到荷 $q$ 只损失至多 $\tau$，因为向量距 $\psi$ 至多 $\sqrt\tau$。这给 (6)。

以下固定非负积分一的光滑核 $h$，支在 $(-1,1)$。对一枚收缩 $T$ 作宽 $u$ 的平面实时间平均，记
$$
       T_t=e^{\mathrm i tH}Te^{-\mathrm i tH},\qquad
       C'=\int h_u(t) T_t\,dt,\qquad
       e_u=\sup_{|t|\le u}\|(T_t-T)\Omega\| .
$$
若 $1-\|T\Omega\|^2\le w$，则
$$
 \begin{aligned}
   1-\|C'\Omega\|^2&\le w+e_u^2,\\
   J(C',z')&\le C_h(\sqrt w+e_u+\sqrt{z'})/u
                                    \qquad(z'\ge w+e_u^2).
 \end{aligned}                                                      \tag{7}
$$
确实第一式是向量方差。对 $C'$ 的导数换核，按算子范数付 $C_h/u$，作用在真空上先减 $T$，只付 $C_h e_u/u$。又有
$$
  1-C'^*C'=\int h_u(t)(1-T_t^*T_t)\,dt+
          \int h_u(t)(T_t-C')^*(T_t-C')\,dt .
$$
求平面时间导数时两项均只需换核，第二项内的均值导数相消。作用于真空，第一项按正收缩付 $C_h\sqrt w/u$，第二项按两个因子的算子范数和向量范数付 $C_h e_u/u$。证得 (7)。

给定 $M\ge J(C,z)$ 并设 $\sqrt z\|[H,F]\|\le M$。取 $0<\theta<1/4$，$z'=\theta z$。令
$$
         \tau=\theta z/1000,\qquad
         u=\frac{\sqrt{\theta z}}{10(C_0+1)M}.
$$
只要 (4) 的两行均至多 $\tau$，先作 (6) 再磨光。由 (5)，$e_u\le 2\sqrt\tau+u\|H\psi\|\le\sqrt{\theta z}/2$。由 (6)–(7) 可取绝对常数 $K>1$，与 $\theta$ 无关，使
$$
 \boxed{\quad
       1-\|C'\Omega\|^2\le z',\qquad J(C',z')\le KM,\qquad
        \|(C'-C)\Omega\|\le4\sqrt z .
       \quad}                                                       \tag{8}
$$
特别 $C'$ 仍为荷 $q$，只须将 $\mathcal N$ 的开集再留 $u$ 的时间余量。

## 起步时的窄频带

在原开盒内取严格较窄的主正方形，边长 $W'<1$，另留有正距的辅助空间。可固定时间带足够窄。由[成功率趋一 (1)](success.md)得荷 $q$ 收缩 $T$，记 $w=1-\|T\Omega\|^2=o(1)$，并有
$$
                   \|H^{1/2}T\Omega\|^2\le (a_*/W'+o(1))P .
$$
对任意这类收缩能选 $u=u_q$，使
$$
             uP\to0,\qquad (w+e_u^2)/(uP)\to0 .
$$
事实上以 $\mu$ 表 $T\Omega$ 的能谱测度，$e_u^2\le\int\min(4,u^2 x^2)\,d\mu(x)$，故
$$
              \int_0^\infty \frac{e_u^2}{uP}\frac{du}{u}
                 \le C P^{-1}\int x\,d\mu(x)\le C_{W'} .
$$
取 $\epsilon_q\ge w$ 为趋零正数，在 $\sqrt{\epsilon_q}\le uP\le\epsilon_q^{1/4}$ 上取对数平均即可。按 (7) 磨光，取 $z_0=w+e_u^2+(uP)^2$。得到 $C_0'$、$M_0\ge P$，满足
$$
  1-\|C_0'\Omega\|^2\le z_0\to0,\quad J(C_0',z_0)\le M_0,\quad
                   M_0\sqrt{z_0}=o(P).                             \tag{9}
$$
可取 $M_0=P+C\sqrt{z_0}/u$。磨光不增加真空能量。这一步只从有限平均能量出发，不假定接近最优的收缩有额外的高能矩。

## 可和的迭代

固定 $\theta$ 充分小使 $K\sqrt\theta<1$，令
$$
                z_n=\theta^n z_0,\qquad M_n=K^n M_0 .
$$
在辅助空间取沿直线排列的中心，其相邻距离为 $100 R_n$，$R_n=c(n+1)^{-2}$。取 $c$ 小到所有这些中心及各自半径 $10R_n$ 的双锥均留在原开盒内，且与主盒严格类空。固定
$$
                   \frac1{2d}<\alpha<\frac12,\qquad
                     r_n=R_n z_n^\alpha/8 .
$$
在第 $n$ 枚半径 $r_n$ 的双锥内取荷 $q$ 收缩 $F_n$ 满足
$$
            1-\|F_n\Omega\|^2\le\theta/4000,\qquad
            \|[H,F_n]\|\le C_\theta P/r_n .
$$
确实用[成功率趋一](success.md)在单位小双锥内的方盒，先以小固定倍 $c_\theta/P$ 磨光，再放缩至所定双锥。原真空能量至多 $CP$，故磨光的范数误差至多 $C\sqrt{c_\theta}$，足以固定所需成功率。对所有充分大 $|q|$ 可用同一 $C_\theta$，对 $n$ 不需再取荷极限。

因 $d\alpha>1/2$ 且 $L_{|q|}\to\infty$，有
$$
      (4r_n/R_n)^d\sqrt{z_n}
                   +4(4r_n/R_n)^{L_{|q|}}\le\theta z_n/4000
$$
对充分大的 $|q|$ 一致于所有 $n$。又
$$
      \sqrt{z_n}\|[H,F_n]\|
             \le 8 C_\theta P\,R_n^{-1}z_n^{1/2-\alpha}
             \le M_n .
$$
最后一步由 $1/2-\alpha>0$、$M_0\ge P$ 及 $z_0\to0$，同样一致于 $n$。因此每步均可用 (8)。具体取 $\mathcal N$ 对应的开集为先前区域并上以新中心和零时刻为中心的半径 $2R_n$ 双锥，包含该步所需短移。每次磨光导致的时间加宽总量，从第 $n$ 步算起至多 $C\sqrt{z_n}/M_n=o(R_n)$，这里小量对 $n$ 一致。因此所有后续开集都由略放大的主盒及相应半径至多 $3R_j$ 的已用双锥覆盖。新双锥所需类空条件一直保持。

由此从 $C_0'$ 得到同荷局部收缩列 $C_n'$。按 (8) 向量 $C_n'\Omega$ 的范数差可和，其极限为单位向量。又由能量插值，
$$
     \|H^{1/2}(C_{n+1}'-C_n')\Omega\|
            \le \big[4\sqrt{z_n}(M_{n+1}+M_n)\big]^{1/2}.
$$
右侧之和至多 $C(\sqrt{z_0} M_0)^{1/2}=o(\sqrt P)$，因为 $K\sqrt\theta<1$。取算子弱聚点 $V$，它仍在原局部代数内，有荷 $q$ 且为收缩，作用于真空正是上述单位极限。因 $1-V^*V\ge0$ 且真空分离，得 $V^*V=1$。型闭性给
$$
                    \|H^{1/2}V\Omega\|^2
                             \le (a_*/W'+o(1))P .
$$
先固定几何，最后令 $W'\uparrow1$，得到 (1) 第二行。

所有充分大的正负荷已可用。任一剩余整数是两个这样整数的和，在盒内取两枚严格类空的小盒分别制备，等距元相乘仍等距，能量由[分离能量相加](../lattice/kraus.md)有限。下界为[方形通道下界](channel.md#结论)的特例，完成 (1)。
