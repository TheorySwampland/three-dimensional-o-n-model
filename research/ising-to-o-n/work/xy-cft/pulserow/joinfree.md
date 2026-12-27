# 一段自由侧壁的直筒可分开或合拢

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[自由柱的反向比较](cylinder.md)、[热回返的逐点界](../operator/return.md)和[带任意端图的比较](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)。这里的外图允许两端已经相通，读数也不必分成两份。不预设 W。

## 一张图的两个接口

取两边长均与 $n$ 同阶的格点矩形 $D$，$S$ 是此横截面直筒的对称传递，首值一，正单位首向量 $\omega$。侧壁自由，无外场，端层横键各取一半。真角底测度为 Haar 概率。外图可以是任意带非负纵场的铁磁 XY 图，有两份标号为 $D$ 的口。外图在两口给定角后积分，所得端数据记为 $L(x,y)$，读一份外图中 $0\le F\le1$ 后记为 $L_F(x,y)$。允许 $F$ 读口上角和外图的其余任意角，也允许两口间另有通路。要求 $L$ 本身由非负场铁磁端图得到，可以有额外的非负端层横键、角硬钉及接线。端层的两半横键权只在端图与直筒各自实际保留时才算入。端数据先按测度理解，外图和 $L_F$ 用同一常数归一到 $\langle\omega,L\omega\rangle=1$。

令 $m/n$ 在固定正紧区间内。把两个口用 $m$ 步的同截面直筒接起来，或分别挂一根独立的半无限长同截面直筒。相应读数均值为
$$
      p_m(F)=\frac{\operatorname{Tr}(L_F S^m)}
                        {\operatorname{Tr}(L S^m)},\qquad
      p_\infty(F)=\langle\omega,L_F\omega\rangle .
$$

任取 $i/n,j/n$ 也在正紧区间，$p^{\rm cut}_{i,j}$ 表两口各挂独立的同截面自由柱，分别长 $i,j$，最后一层取半层权。则
$$
 \boxed{\quad
          p_m(F)\to0\quad\Longleftrightarrow\quad
          p_\infty(F)\to0\quad\Longleftrightarrow\quad
                        p^{\rm cut}_{i,j}(F)\to0 .
      \quad}                                                       \tag{1}
$$
特别允许 $i+j=m$，即在直筒中间把某层复制为两份不接触的自由端。若只要从 $p_\infty(F)\to0$ 推出 $p_m(F)\to0$，两口上只须各在一段真正的自由侧壁柱后才与任意端图相接，其余结构均可放入 $L$。若最后要把直筒的侧壁补上正场，补场处和所读区须有正距，且实际补场要另有[真角上盖](../screen/ground.md#先把背景钉住)所需的曲率。这个条件不在 (1) 本身内。

## 无测试时的归一化

置 $f_l=S^l1,\ Z_l=\langle1,S^l1\rangle,\ c=\langle1,\omega\rangle,\ a_l=f_l/c$。以下 $l/n$ 总在指定的正紧区间内。用[自由柱 (1)–(2)](../operator/return.md)和[两端比较 (5)–(6)](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)有
$$
   c^2\le Z_l\le C c^2,\qquad
       \|a_l\|\le C,\qquad
       S^{2l}(x,y)\le \sqrt{S^{2l}(x,x)S^{2l}(y,y)}
                      \le C a_l(x)a_l(y).
$$

两端比较的证明在自由侧壁下原样成立，因该处混合压强上盖本来就先去场。于是
$$
         C^{-1}\le\langle a_i,L a_j\rangle\le C .
$$
确实先在第二个口挂 $\omega$，把首口的 $\omega$ 换成 $a_i$，再将这根自由死端放入第一口的外图，把第二口的 $\omega$ 换成 $a_j$。每次比较的另一端都是非负纵场的铁磁端图。相同理由允许这两根死端用任意铁磁封帽，按与 $\omega$ 的配对归一。

写 $m=i+j$，两侧步数均与 $n$ 同阶。核的 Cauchy 逐步给
$$
             S^m(x,y)\le C a_i(x)a_j(y) .
$$
另一方面将两根分别长 $i,j$ 的自由死端最外一层按同位接线，最后取接线前两层角相等处的差角密度。此密度至少是在另一头无 $L$ 时的相应数值。事实上 $L$ 给出的端图可以先把外图其余点独立放入，再施非负强度边和正场。差角全零处的密度用逐点 Fejér 核的积取极限，单调性就是 Ginibre。两端被接起的半层横键恰合一层。因此
$$
 \frac{\operatorname{Tr}(L S^m)}{\langle f_i,Lf_j\rangle}
       \ge\frac{Z_m}{Z_i Z_j},\qquad
       \boxed{\qquad C^{-1}\le\operatorname{Tr}(L S^m)\le C .\qquad}  \tag{2}
$$
所用差角底测度是各格 Haar 概率之积。正硬钉或端图接线可先取有限场有限耦合再放开。

## 任意联合读数的夹持

设 $b/n$ 在正紧区间，置 $Q=S^b L_F S^b$。它非负且 Hilbert–Schmidt 范数有统一上界。展开平方后，$L_F\le L$，用两次 $S^{2b}(x,y)\le C a_b(x)a_b(y)$，即得
$$
          \|Q\|_{\rm HS}^2\le C\langle a_b,L a_b\rangle^2\le C'.
$$
若 $p_\infty(F)\to0$，则 $\langle\omega,Q\omega\rangle\to0$。由[自由柱反向估计 (2)](cylinder.md#结论)，
$$
                   \lim_{M\to\infty}\limsup_n
                      \|\mathbf1_{\{a_l>M\omega\}}a_l\|_2=0 .        \tag{3}
$$
确实 $a_l^2=(Z_{2l}/c^2)u_l$，前面的因子有界。把 $\langle a_u,Q a_v\rangle$ 两槽分别在 $M\omega$ 以下截断，所得至多为 $M^2 p_\infty(F)$，其余部分由 (3) 及 Hilbert–Schmidt 范数控制。故对任意正比例长度 $u,v$，
$$
                         \langle a_u,Q a_v\rangle\to0 .
$$
对既定 $i,j,m$ 先取 $b$ 小于三者的四分之一且仍与 $n$ 同阶。令 $u=i-b,\ v=j-b$，配合无测试下界，得到 $p^{\rm cut}_{i,j}(F)\to0$。再任意分 $m-2b=u+v$，$u,v$ 均与 $n$ 同阶。以 $C a_u(x)a_v(y)$ 上盖 $S^{m-2b}(x,y)$，结合 (2)，即得 $p_m(F)\to0$。

## 反向

若 $p_m(F)\to0$，仍取上述 $Q$，有
$$
       \langle Q^\top,S^{m-2b}\rangle_{\rm HS}\to0 .
$$
把 $S^{m-2b}$ 分成两段长度都与 $n$ 同阶的正热步，保留前段 $S^u$ 作为二阶向量输入，它的 Hilbert–Schmidt 范数有统一上界。另一段是在两份角表上沿一个坐标作正转移。按[正时间的零值传递 (7)](double.md#两侧各自保留两个时间参数)，后段可换成任意固定正比例长度。自由侧壁的谱隙与热迹给出
$$
     \lim_{A\to\infty}\limsup_n
     \|S^{u+\lfloor An\rfloor}-|\omega\rangle\langle\omega|\|_{\rm HS}=0
$$
（按[自由横截面的热对角](../operator/return.md)取迹）。所以 $p_\infty(F)=\langle\omega,Q\omega\rangle\to0$。

若 $p^{\rm cut}_{i,j}(F)\to0$，则 $\langle a_i,L_F a_j\rangle\to0$。在 $Q$ 的两槽，把 $a_{i-b},a_{j-b}$ 各留一半时间，由余下步数的正转移逐槽使用同一零值传递。令新增长度依次趋于无穷，两槽都趋于 $\omega$，因与 $\omega$ 的内积为一，二阶有界，再用谱隙即可。故 $p_\infty(F)\to0$。这一步对两根死端上的任意铁磁封帽也成立，预留一半时间后的范数界及无测试下界由[端图比较 (5)–(6)](../twoleg/rectangle.md#一段正侧壁与任意端部外挂)给出。

反过来一旦 $p_\infty(F)\to0$，在每根分别挂的死端上使用任意铁磁封帽也仍趋零。确实若该帽给非负端数据 $h$，则以 $u+v$ 步传到口上，有
$$
          \frac{S^{u+v}h}{\langle\omega,h\rangle}
               \le C a_u\left\|\frac{S^v h}{\langle\omega,h\rangle}\right\|
               \le C' a_u
$$
逐点成立。这里 $u,v$ 都是正比例长度，用 $S^{2u}$ 的热对角和端图比较即可。然后用 (3) 和上一节的夹持。

## 混合侧壁所需的输入

若同样的横截面有固定侧壁正场，沿时间保持不变，(1) 的证明所需的额外输入仅是相应的 (3)。此时保持端层横键和侧壁场各取一半，差角接线时仍恰好复原一层；(2) 和有界性只用去场后的曲率。[正侧壁热回返](../mask/pillar.md#在正侧壁下取热对角)给所需上盖与谱隙。这个归约本身没有证明四面正壁的 (3)。
