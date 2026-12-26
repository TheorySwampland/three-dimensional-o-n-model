# 一对沿平面平坦的镜像窗

**研究推导，待复核。** 沿[分离二点的磁假设](pair.md)取 $R=a^{-1}\to\infty$，允许齐次调温。现在**去掉**该页的方差假设 (1)。下面只控制一对不读接触项的窗。两个支撑的内部由一张平面隔开，闭支撑可沿这张平面相交。另给一个不需要任何附加假设的原格二择一。

## 一组固定形状的法向窗

取第 $0$ 轴作时间，写点为 $(s,y)$。对实光滑紧支法向窗 $B=\eta(s)\psi(y)e_0$，反射 $\theta B$ 将 $\eta(s)$ 换为 $\eta(-s)$，按轴向量不变号。记
$$
 B_r(x)=r^{-1}B(x/r),\qquad
 r_j=2^{-j},\qquad
 H=\sum_{j\ge0} e^{-j^2}B_{r_j},\qquad
 P_R(f)=\mathbb E_0 I_R(f) I_R(\theta f).
$$
取非负非零 $\eta$ 支在 $(1/16,1/8)$，非负 $\psi\in C_c^\infty(\mathbb R^2)$ 满足
$$
                 \widehat\psi(q)\ge c e^{-C\sqrt{|q|}} .           \tag{1}
$$
例如取非负光滑紧支实峰的自相关 $\phi$，归一积分一，把 $\psi$ 取为 $\sum_{k\ge0} e^{-2^{k/2}}2^{2k}\phi(2^k y)$。各项 Fourier 变换非负，只须保留第一个 $2^{-k}|q|$ 足够小的项。两个级数都在光滑紧支拓扑收敛。

$H,\theta H$ 在 $s=0$ 的全部导数为零。任何支在对角的二点分布在 $H\otimes\theta H$ 上都为零，因为在紧集上阶数有限而该测试在对角平坦。逐键积分时两个窗也没有共同键，镜面过格点，故 $P_R(H)$ 只读实角流的负二点。对 $B_r$ 还具有严格正的支撑间距。

**定理。** 若 $\sup_R P_R(H)<\infty$，有模型与固定形状常数 $c_*,\delta>0$ 使
$$
 \boxed{\quad
 \liminf_{n\to\infty}\frac1n
  \#\{1\le j\le n:\ \limsup_R P_R(B_{r_j})\ge c_*\}\ \ge\ \delta .
 \quad}                                                            \tag{2}
$$
可以先沿任何指定再取列工作。特别地，如果分离窗各自有极限，(2) 直接读这些极限。即使没有 $\sup_R P_R(H)<\infty$，只要 (2) 失败且分离窗各自有极限，就有 $P_R(H)\to\infty$。否则在有界子列上用 (2) 即得矛盾。

这个输入由[单一非梯度窗方差有界](pair.md#一个窗读出尺度)保证。也可完全允许发散的接触扣除，只要扣除后对这**一对**平坦窗有界即可。若另有严格分离镜像窗 $B_{r_j}$ 与规范侧二点逐个匹配，便有 $e_l^2 L_l\to\infty$。再对相同窗各将镜面移近 $r_j/32$ 后有有限匹配，即有 $\sup_l M_l L_l<\infty$。理由是[规范侧的方差界](scale.md#短距窗口)在 $B_r$ 上为 $b_l r\|B\|_2^2$，而移动镜面给出指数因子 $\exp(-r M_l L_l/16)$。只需一个极限严格正的 $j$ 作后一比较。

## 转移谱怎样读这组窗

记 $N_R(l)=-\langle j_0(0)j_0(le_0)\rangle_{\beta_R}$，$U_R(l)$ 沿用[另一轴值](pair.md#一个窗读出尺度)。以 $j_0(0)$ 作正半空间向量，记[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)下的转移测度为 $\nu_R$，步长为一，能量记为 $E$，横动量 $p\in(-\pi,\pi]^2$。由反射把第 $0$ 键移到第 $-1$ 键，
$$
        N_R(l)=\int e^{-(l-1)E}\,d\nu_R(E,p)\qquad(l\ge1).
$$
写 $d=rR$。正侧 $B_r$ 对应的谱乘子恰为
$$
  V_d(E,p)=
   \left(\sum_{m\ge0} e^{-mE}\int_{m/d}^{(m+1)/d}\eta(v)\,dv\right)
   \left(\sum_{x\in\mathbb Z^2}\psi(x/d)e^{ip\cdot x}\right).
$$
第二因子由 Poisson 求和为 $d^2\sum_k\widehat\psi(d(2\pi k-p))$，故所有 $V_d$ 非负，且
$$
         V_d\ge c d^2 e^{-dE/8-C\sqrt{d|p|}} .
$$
用 $E\ge c_0|p|$，对 $d\ge8$ 吸收根号到所剩空带，得到
$$
 \begin{aligned}
 P_R(B_r)&=\int V_d^2\,d\nu_R\ge c d^4 N_R(\lfloor d\rfloor),\\
 P_R(H)&=\int\left(\sum_{j\ge0} e^{-j^2}V_{r_jR}\right)^2d\nu_R
                \ge e^{-2j^2}P_R(B_{r_j})\qquad(j\ge0).
 \end{aligned}                                                     \tag{3}
$$
$E=\infty$ 处按实际整数步读数，第一行所需的下界在该处为零。每个固定格距还可先截断 $H$ 再传递有限边表。这里利用的是不同尺度之间的交叉反射为非负，不对同侧两个流的点值作符号假设。

## 不让内半径的对数集中

设 $P_R(H)$ 一致有界。按 (3) 和 $N_R$ 单调性，若 $8\le l\le R$ 则取 $r_jR\in[l/2,l]$，在 $l<16$ 时也可直接用粗界。由[同温度的两轴比较 (5)](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)，有
$$
          \log\big(1+l^4(N_R(l)+U_R(l))\big)
                   \le C_H+C(1+\log^2(R/l)),\qquad 1\le l\le R.      \tag{4}
$$
固定小 $l$ 用 $\beta_\chi^2$ 即可。两条轴值都是不增的正转移矩。在各个固定的正距离紧区间，可将 $R^4 N_R(\lfloor tR\rfloor),R^4 U_R(\lfloor tR\rfloor)$ 再取到局部一致极限 $N(t),U(t)$。例如在距离 $t/2$ 留两端转移，利用 $\sup_E (1-e^{-E})e^{-tRE/4}=O(1/(tR))$ 得等度连续的线性插值。没有用完整乘子的极限。

(4) 的可积上盖使[单键极限估计 (5)](pair.md#单键估计传入极限)原样成立，磁轴值仍可按该节再取。下文只用其不等式与[磁下降平均 (6)](pair.md#短距离的计数)，不需要那个证明中的质量分解。记
$$
                   w_j=r_j^4 N(r_j).
$$
则 $w_{j+1}\ge w_j/16$，$\log(1+w_j)\le C_H+C(1+j^2)$。对于 $t\in[r_{j+1},r_j]$，
$$
                    t^4 U(t)\le C w_{j+2},                          \tag{5}
$$
由两轴比较取固定倍率再用单调性得到。

给定 $0<\tau\le1$。在 $1,\ldots,n$ 中标记 $w_i\ge\tau$，将每一段相连标记往前扩展同样多步。若标记数少于 $n/64$，如[前页的计数](pair.md#短距离的计数)，对充分大的这种 $n$ 可取未覆盖的 $n/8\le j\le n/4$，使 $D(r_j)\le C_1$。对于 $j\le i\le n/2$，必有
$$
                         w_i\le \tau 16^{i-j} .
$$
事实上若 $i$ 所在的标记段长为 $m$，其后还存在未标记项，且 $m\le i-j$，反推即可。对数平均用 (5) 分壳，得
$$
 \begin{aligned}
 J(r_j)
 &\le \sum_{k\ge0}2^{-k}\log(1+C w_{j+k+2})\\
 &\le \sum_{k\ge0}2^{-k}\log(1+C16^{k+2})
          +\sum_{k\ge n/4-2}2^{-k}(C_H+C(1+(n+k)^2)).
 \end{aligned}
$$
后项趋零。故 $w_j\ge c\exp[-C(D(r_j)+J(r_j))]$ 给出与 $\tau$ 无关的正下界，先取 $\tau$ 足够小便矛盾。由 (3) 即得 (2)，可取 $\delta=1/64$。

平坦窗只用于取得 (4) 的上盖。仅凭每对闭支撑有正距的窗各自收敛，尚不能直接对 $H$ 的无限和交换极限。
