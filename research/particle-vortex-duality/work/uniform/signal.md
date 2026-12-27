# 单面真实线性磁通在两倍冻结质量以下的窄窗有谱

**研究推导，待复核。** 取[对偶角表示允许的镜面选择](dual.md#反射空间)，特别是固定质量压强可微点的任一周期聚点，或任意质量两个单侧真空。令 $c_0\le c<c_\chi$，$M=M(c)\downarrow0$。对原模型的标量二次项任意，四次耦合 $\lambda>0$，本页的**上界**不要求标量冻结。与[正标记给出的谱下界](gap.md)合用时才需要大半径。

## 定理

设 $M_X^\parallel,M_X^\perp$ 分别为时间方向法向、切向的实际格步质量。它们由正距二点
$$
       N(j)=E_v X_2(0)X_2(je_2),\qquad
       U(j)=-E_v X_0(0)X_0(je_2),\qquad j\ge1
$$
的指数率给出。以 $B_t$ 表一条时间键的[角流插入](dual.md#一步隔开的无界读数)，$B_t^*=-B_t$。在实际正转移中记
$$
       \nu_N(dE)=\|\mathbf1_{dE}(H)B_t\Omega\|^2,\qquad
       \nu_U(dE)=\|\mathbf1_{dE}(H)Y_0(0)\Omega\|^2 .
$$
允许把零转移的质量放在 $+\infty$，则 $N(j)=\int e^{-(j-1)E}d\nu_N(E)$，$U(j)=\int e^{-jE}d\nu_U(E)$。它们恰给原真流的矩，因为两异键的角协方差与真流协方差相反。对任一 $\epsilon>0$，存在 $C_\epsilon<\infty$，使充分小 $M$ 下
$$
      \boxed{\qquad
          \nu_N([0,(2+\epsilon)M])\ge M^{C_\epsilon},
          \qquad M_X^\perp\le M_X^\parallel\le(2+\epsilon)M .
         \qquad}                                                  \tag{1}
$$
常数对 $v,\lambda$ 及上述真空选择一致。$M^{C_\epsilon}$ 是一个原格下界，未给按 $M^{-4}$ 归一的固定宽度谱质量有一致正下界。

## 只需一个裸单极

设 $d<1/2$ 充分接近 $1/2$，使 $d(2+\epsilon)>1$。取
$$
         L=\lceil K_\epsilon M^{-1}\log(2/M)\rceil ,
$$
其中 $K_\epsilon$ 足够大。用 $A=Z_0,B_0=\overline Z_{Le_1}$，两点都在时间零。则
$$
          \langle\Omega,A B_0\Omega\rangle
                \ge G_c(Le_1)\ge a L^{-2} e^{-ML}.                 \tag{2}
$$
第一式不需高半径。给定任意半径在[和差核 (2)](bracket.md#由两份不同的键权比较)中与零角点质量比较，再以原真空半径律平均即可；送周期时只须冻结 $c$ 无序。第二式由[整层下界](slope.md#整层原子) $H_L\ge e^{-ML}$。距轴横向超过 $2L$ 的尾至多 $C(L+M^{-1})^2e^{-2ML}$，其余每一点至多 $G_c(Le_1)$，由横向平移酉性和 Cauchy–Schwarz。

在[局部荷使用的高斯平滑](local.md#记号)后仍有
$$
       \Re\langle\Omega,A^\circ B_0^\circ\Omega\rangle
                      \ge a' L^{-2}e^{-ML}.                       \tag{3}
$$
按[两个横片的高斯比较](../separation/distance.md#可移动的空间间距)说明。$W(z)=\langle\Omega,A e^{-LzH}P B_0\Omega\rangle$ 在 $\Re z>0$ 有界全纯。以第一空间轴重读，两端是同一位置 $Z$ 的反射配对，沿原时间的切向位移用主支动量。由[坐标谱锥](dual.md#反射空间)的粗界，有一份全纯函数 $F(z)$ 在 $|\Im z|<a_0$ 上模至多一，在正实格网 $Lz\in\mathbb N$ 与 $W$ 相同，$F(0)=\langle\Omega,A B_0\Omega\rangle$。因此在 $a_b+it,\ |t|\le a_0/2$ 两者相差超幂小，$a_b=(\log L)^{-2}$，用[实格插值及三圆](../bound/causal.md#实格样本的全纯延拓误差)。两片实时间高斯合成的卷积向右移到 $a_b$，删尾、替换为 $F$ 再移回；各误差超幂小。$F(it)$ 与 $F(-it)$ 的平均在粗谱锥的条带内给正谱多乘 $\cosh(Lt p_{\rm time})\ge1$，遂得 (3)。这一步允许 $T$ 有零空间，因为插值样本之间至少有一个正格步。

## 真空荷与紧时间窗

用[单位传播锥内的局部荷 (1)](cone.md#真空局部荷)，对 $[-d,d]$ 中任一实偶概率测度 $\gamma$ 的时间取平均。取真空 Cauchy，两个交换子次序的上界均只用荷作用在真空上的范数。$A^\circ,B_0^\circ$ 是收缩，荷在真空上的谱乘子为
$$
   -i(1+e^E)\phi(E)\,e^{-(L a_t E)^2/2}\widehat\gamma(LE)/2
$$
乘以水平权 $\chi$ 下各时间键的 $B_t\Omega$。第一因子除 $\widehat\gamma$ 外有共同常数界。记 $D=(2+\epsilon)M$，选
$$
          \widehat\gamma(LE)
                =\frac{\cos(dL\sqrt{E^2-D^2})}{\cosh(dLD)}.
$$
这是[定宽波方程](../separation/front.md#固定时间宽度的余弦)在初位移为点质量、速度零时的归一基本解，变量为除 $L$ 后的时间。更具体地，初值 $\delta_0$，方程 $w_{uu}=w_{tt}+(LD)^2 w$，在 $u=d$ 取值；一维波 Duhamel 级数逐项正，支在 $[-d,d]$，总质量为 $\cosh(dLD)$。故全轴有界一，在 $E\ge D$ 上至多 $2e^{-dLD}$。

低频用 $\sum|\chi_x|\le C L^2$，高频用[跨层板界 (3)](dual.md#一步隔开的无界读数) $\|B_\chi\Omega\|\le C L$。合并 (3) 得
$$
      a' L^{-2}e^{-ML}
          \le C_d L^2\sqrt{\nu_N([0,D])}
                         + C_d L e^{-d L D}+O(L^{-\infty}) .
$$
$d(2+\epsilon)>1$，取 $K_\epsilon$ 足够大，则后两项可吸收。于是 $\nu_N([0,D])\ge a_d L^{-8}e^{-2ML}$，给 (1) 的第一式及法向质量上界。这里没有把母函数弱收敛当作谱底收敛。

## 切向分量

由 $\partial X=0$ 逐配置成立，令
$$
                  C_0=\sum_{i=0,1}(Y_i(0)-Y_i(-e_i)).
$$
对 $j\ge2$，
$$
         N(j+1)-2N(j)+N(j-1)
                        =\langle C_0\Omega,T^j C_0\Omega\rangle
                        \le16 U(j).                               \tag{4}
$$
第一步是把两处法向后差改成空间散度，异键从 $X$ 换成 $Y$ 的负号正好抵消法向二差的负号。第二步用 $T^{j/2}$ 和空间平移酉性。$\nu_N$ 在零能无原子，因[真实高斯支配](../lattice/maxwell.md#定理二分出-coulomb-自能)给连续 $n$ 根法向键的平均方差至多 $c/n$，而各正时差的 $N$ 非负且不小于该原子。故 (4) 的左端与 $N$ 的率相同，左端谱乘子是 $e^{-(j-2)E}(1-e^{-E})^2$，从而 $M_X^\perp\le M_X^\parallel$。

还有一个原格谱窗版本。由 (4) 第一式的全部矩，在有限能量上
$$
       \|\mathbf1_{dE}(H)C_0\Omega\|^2=(e^E-1)^2\,\nu_N(dE)
                                                    \le16\nu_U(dE).
$$
确实先用变量 $e^{-E}$，从 $j=2$ 开始的矩确定两边乘 $e^{-2E}$ 的正测度，再除回；最后的不等式对同一谱窗用 Cauchy 即得。若 $v\ge C/M$ 足够大，[两路下界](gap.md#定理)给两份谱均无 $E<M$ 部分，则 $\nu_U([0,(2+\epsilon)M])$ 同样至少有一个 $M$ 的固定幂下界。
