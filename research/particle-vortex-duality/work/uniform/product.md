# 用时间反射重复同一段增益

**研究推导，待复核。** [单带增益](slab.md)对所有充分长的传播成立。要把它用于无穷距离谱底，必须控制带的真空归一。下面在真空角律中先删掉带内所有边，再把两种不同的正角权依次补回。这样不支付大块乘子的最大值。带荷部分只需普通冻结模型的反射正性。

## 参数

设 $c_0\le c<c_\chi$，$m=\min(1,M(c))$。取足够小的 $a_0>0$ 及
$$
       0<s\le a_0 m^{19/4},\qquad
       \mathscr L=\log\frac{2}{sm}.
$$
选
$$
  \begin{aligned}
    h&=\lceil A(m^{-7/4}+m^{-1}\mathscr L)\rceil,\qquad k=4h ,\\
    r&=\lceil A_1 \mathscr L/(s m^{5/2})\rceil,\qquad
                 W=\lceil (sm)^{-10}\rceil .
  \end{aligned}                                                     \tag{1}
$$
$A,A_1$ 为充分大的固定常数，之后把 $a_0$ 取小。$n=r+k/2$ 与 $h,W$ 满足[单带定理](slab.md#定理)。特别 $hs\le a m^3$，因 $sm^{-7/4}\le a_0m^3$，$sm^{-1}\mathscr L/m^3$ 也可按 $a_0$ 一致取小。

对正整数 $b$，将同一形状 $Q_{4W}^\perp\times[-h,h]$ 的带中心放在 $(j-\tfrac12)k$，$1\le j\le b$。这些带的边集互不相交。$J_b$ 为这些带内所有基本方圈。置
$$
      C_b=c I+s T_{J_b}T_{J_b}^\mathsf T,\qquad
      F_b= V_W^{-1}\sum_{x,y} z_{C_b}(x-y),
$$
$x,y$ 两个横坐标都在 $Q_W^\perp$，时间分别为 $-r,r+bk$。冻结全格自由律先在有限边集改动，$b=0$ 为空集。则
$$
     \boxed{\quad
          F_b\ge F_0\exp\{b(-M k+a_2 m^{5/2} h s)\},
               \qquad b=1,2,4,8,\ldots .
           \quad}                                                  \tag{2}
$$
一次选定 $s,c$ 以后，横向半径 $W$ 和首尾余量 $r$ 都不随 $b$ 增长。改动的方圈总数至多 $C b h W^2$。

## 真空代价逐带分离

在单带的全部内边 $E$ 上，旧角权 $U_0=\prod_{e\in E}V_c(D\theta_e)$，新角权
$$
      U_s=\sum_{l\in\mathbb Z^E}
          \exp\{-\tfrac12(l,(c I_E+s B)^{-1}l)+i(l,D\theta|_E)\},
           \qquad B=T_J T_J^\mathsf T|_E .
$$
二者都严格正且 Fourier 系数非负。严格正由正定高斯的 Poisson 求和。记 $P_j$ 是 $U_s/U_0$ 平移到第 $j$ 条带，$\langle\cdot\rangle$ 用全格冻结未改角律。令 $p_0=\langle P_j\rangle$。则
$$
         \left\langle\prod_{j=1}^b P_j\right\rangle
                 \le p_0^b\exp(2b\epsilon),\qquad
     \epsilon=C(1+W)^2(1+h)^3 e^{-a_3 m h}.                        \tag{3}
$$

固定一条带，把其 $E$ 全删，考虑包含该带且各方向留至少 $h$ 步的较大长方盒 $\Lambda$，不接触其它带。盒内是普通 $V_c$ 键，允许刚才的删边。外面有两种选择，其它带任意一部分已改为新角权，或一条都没改。对这两种外部，所有角权都点态非负、Fourier 系数非负且反号对称。记任一外部给出的删边角律为 $\mu$，$\mu_f$ 为 $\Lambda$ 的删边自由律。$S$ 为所删各边的端点。则
$$
          1\le\frac{\mu U_i}{\mu_f U_i}\le e^\epsilon,
                             \qquad i=0,s .                         \tag{4}
$$
下界把外部先积分成附加的非负 Fourier 展开，再逐项用自由角律 Ginibre。上界用[整窗相对密度](threshold.md#正外权与完整整数窗)的长方盒版本。具体地，给定 $\theta_S$ 时外部乘子条件均值在全零角处最大，零角密度由正边界上控。用 $\exp(H\sum_{x\in S}\cos\theta_x)$ 逼近钉角时，每点只在自身半径 $\lfloor h/2\rfloor$ 的自由子盒作一次截断，正边界磁化至多 $C(1+h)^2e^{-M(h/2-2)}$。所有度数及单键对数导数上界不变。以 $H=e^{Mh/4}$ 即得上界，因 $|S|\le C(1+W)^2(1+h)$。可先在充分大的自由图完成，再送全格。此处没有给比值 $P_j$ 假设 Fourier 正性，正性只用于两个单独的 $U_i$。

按 (4)，任何已有带的背景中再加此带的真空配分商，至多为单独在全格放入该带的商 $p_0$ 乘 $e^{2\epsilon}$。逐带相乘即 (3)。

## 带荷的倍增

写 $S_t=V_W^{-1/2}\sum_{x_\perp\in Q_W^\perp}e^{i\theta_{(x_\perp,t)}}$，令
$$
 A_b=\left\langle \overline{S_{-r}}
                   \left(\prod_{j=1}^b P_j/p_0\right) S_{r+bk}\right\rangle .
$$
特别 $A_0=F_0$，$A_1=F_1$，而 $F_b=A_b/\langle\prod P_j/p_0\rangle$，由角 Fourier 定向与反号对称。一条带关于自身中央时间反射不变，因方圈集合和 $B$ 在有向边反射下不变。用时间零过点反射，将带数 $i$ 与 $j$ 的正侧词配对，平移即得 $A_{i+j}$。所有词有界且只读有限角窗。故矩阵 $(A_{i+j})_{i,j\ge0}$ 半正定。特别 $A_{2j}A_0\ge A_j^2$。结合 (3)，
$$
         F_b\ge e^{-2b\epsilon}F_0(F_1/F_0)^b
                                \qquad (b\text{ 为二的幂}).         \tag{5}
$$
没有预设改动后的模型具有正的一步转移。

## 一次传播的冻结分母

横向方窗的自重叠系数为
$\prod_{i=0,1}(1-|z_i|/(2W+1))_+$。故对 $j=2r+k$，
$$
     \frac1{V_W}\sum_{x,y}G_c(x-y)
                     \ge H_j(1-Cj/W-C(j+m^{-1})^2 e^{-M j}).
$$
这里两层时差为 $j$。在横向距离 $\le 2j$ 用重叠系数，外侧用磁指数界并除 $H_j\ge e^{-Mj}$。另有 $F_0\le H_{2r}$。记 $a_j=e^{Mj}H_j$，它不增、对数凸，且 $1\le a_j\le C/m$。所以
$$
          \log(H_{2r+k}/H_{2r})\ge
                        -Mk-\frac{k}{2r}\log(C/m).
$$
最后一项不要求底原子的收敛速度。用[单带增益 (1)](slab.md#定理)放在 $k/2$，有
$$
   \log(F_1/F_0)\ge
      -Mk+a_1m^{5/2}hs
       -\frac{k}{2r}\log(C/m)
       -C\big(j/W+(j+m^{-1})^2 e^{-M j}\big).
$$
由 (1)，取 $A_1$ 足够大可使对数误差至多 $a_1m^{5/2}hs/4$；再取 $A$ 足够大使 (3) 中的 $2\epsilon$ 也不超过同样的量，因为 $m h\ge A\mathscr L$，$W$ 和 $h$ 都至多为 $(sm)^{-1}$ 的固定幂乘常数。最后减小 $a_0$ 可让其余两项也满足相同要求。代入 (5) 得 (2)。
