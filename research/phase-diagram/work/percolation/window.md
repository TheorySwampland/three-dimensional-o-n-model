# 冻结增压的平方根和弱侧三分之二尺度

研究推导，待复核。先在有限有界度图上用[符号](noise.md)或[圆周](exponential.md)的条件指数矩。活动块维数 $a=1,2$，要求 $a<N$。真实作用零场，普通边强 $J_e\in[b_0,b_1]\subset(0,\infty)$。记录投影半径 $r$，记录律为 $\lambda$，条件方向律为 $K$。普通边强改成 $A_e\ge0$，保留记录，所得条件律记为 $K_T$，其中
$$
            T=\sum_{e=ij}(A_e-J_e) X_i\cdot X_j,\qquad
            B=\sum_e(A_e-J_e)^2
$$
及 $X_i$ 为带实际长度的活动块。对同向场 $Y=\sum_i h_i X_i^1$，$h_i\ge0$，记总增压
$$
                F_0(Y)=\log K e^Y,\qquad F_T(Y)=\log K_T e^Y .
$$

## 同一份记录上的全部场

存在非负记录函数 $Z$，$\lambda e^Z\le2$，使所有场表同时满足
$$
     \boxed{\qquad
       \sup_{h_i\ge0}
           \left|\sqrt{F_T(Y)}-\sqrt{F_0(Y)}\right|^2
            \le C\min\{B(1+Z),\,B+Z\}.
       \qquad}                                                       \tag{1}
$$
因而
$$
      \left|\sqrt{\lambda F_T(Y)}-\sqrt{\lambda F_0(Y)}\right|
                                     \le C\sqrt B .                \tag{2}
$$
常数只读 $N$、度上界和原边强范围。新表任意，不要求与原表同序。

若 $B=0$ 则直接成立。否则由任意实倍数的条件中心化指数矩，取足够大常数 $C_0$，可令
$$
       Z=\log K e^{(T-KT)^2/(C_0 B)},\qquad \lambda e^Z\le2.
$$
写 $D(t)=\log K e^{t(T-KT)}$。逐记录有
$$
             D(t)\le C t^2 B+Z,\qquad D(t)\le C t^2 B(1+Z).
$$
第一式用平方配方。第二式先用幂次 $1/(1+Z)$ 将标准化变量
$W=(T-KT)/\sqrt{C_0B(1+Z)}$ 的条件平方指数矩压至 $e$。因 $KW=0$，在 $|s|\le1$ 用 $e^{sW}\le1+sW+s^2 W^2e^{|W|}$，在 $|s|>1$ 用第一式相同的配方，得 $\log K e^{sW}\le C s^2$。

零场条件核有 $F_0(pY)\ge p^2 F_0(Y)$ 及 $F_0(Y/p)\le p^{-2}F_0(Y)$，$0<p<1$。单轴时积分[符号射线比值](../dilation/ray.md#结论)的不增性。圆周时用[有限图的 Lee–Yang 乘积](../../../ising-to-o-n/work/lee/response.md#单点谱表示)对每个固定非负射线的结论，每个因子只用 $\log(1+x)/x$ 不增。对 $K e^{pY}$ 与 $K e^{Y+T}$ 分别用 Hölder 得
$$
 p F_0(Y)-D(1)-\frac{1-p}{p}D\left(-\frac{p}{1-p}\right)
       \le F_T(Y)
       \le p^{-1} F_0(Y)+(1-p)D\left(\frac1{1-p}\right).
$$
取 $1/2\le p<1$，两侧的费用都至多 $C b/(1-p)$，其中 $b$ 可取 $B(1+Z)$ 或 $B+Z$。若 $F_0\le4 b$ 就取 $p=1/2$，否则取 $1-p=\sqrt{b/F_0}$，再除以两平方根之和。即得 (1)，再用二范数三角不等式得 (2)。

## 三维真实温度抽到的记录

三维最近邻零场，$m_*(\beta)=0$。按[冻结压强](../resample/box.md#冻结压强的统一逼近)的记号，$P^{(a)}_\beta(t,h)$ 是按真实 $\beta$ 的平移不变态 $\pi$ 抽记录，再以 $t$ 在条件方向图上读齐场 $h$ 的每点增压的平均极限。只在这一平移不变类中使用[状态分类](../../input/README.md#哪些温度必须分清)。写 $P_\beta(h)$ 为真实增压。则
$$
 \boxed{\qquad
    \left|\sqrt{P^{(a)}_\beta(t,h)}
                 -\sqrt{P^{(a)}_\beta(\beta,h)}\right|
                              \le C|t-\beta| .
      \qquad}                                                        \tag{3}
$$
在 $Q_R$ 先取原图自由边界用 (1)。按 $\pi$ 抽取该盒记录时，密度相对自由记录至多为 $e^{C R^2}$，只断边界。故 $\pi Z\le C R^2+\log 2$。用 (1) 的 $B+Z$，两边除体积并取二范数，送 $R\to\infty$ 即得 (3)。

以 $X_l=\sum_{x\in Q_l}\pi(s_0\cdot s_x)$。令 $\widehat\chi^{(a)}_\beta(t)$ 为全格冻结自由图上实际第一分量的二点行和，再按 $\pi$ 平均，允许无穷。$\widehat m^{(a)}_\beta(t)=\partial_h^+ P^{(a)}_\beta(t,0)$。对 $s>0$ 充分小，有
$$
 \boxed{\begin{aligned}
 \widehat\chi^{(a)}_\beta(\beta-s)&\ge c X_{\lfloor c_0 s^{-2/3}\rfloor},\\
 \widehat m^{(a)}_\beta(\beta+s)&\le
                    C\inf_{0<h\le1}\frac{P_\beta(h)+s^2}{h}.
 \end{aligned}}                                                      \tag{4}
$$
第一行令 $l=\lfloor c_0s^{-2/3}\rfloor$，$h_l=(l^3 X_l)^{-1/2}$。由[原温度的两个界 (5)](../resample/box.md#原温度的两个界)，$P^{(a)}_\beta(\beta,h_l)\ge c l^{-3}$。取 $c_0>0$ 充分小，(3) 在 $\beta-s$ 留下同阶下界。条件核有限自由图上 $F_T(h)\le h^2 K_T[(\sum_i X_i^1)^2]/2$，再用自由增图及平移不变，给每点增压上界 $h^2\widehat\chi^{(a)}_\beta(t)/2$。这就证明第一行。第二行只用原温度的上界 $P^{(a)}_\beta(\beta,h)\le P_\beta(h)$、(3) 和凸性。推论如下。

* 在任意 $\beta\in\mathcal D_N$ 且 $m_*=0$，有 $s^{2/3}\widehat\chi^{(a)}_\beta(\beta-s)\to\infty$，由[盒和超线性](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。当 $N\ge3$ 且 $\beta=\beta_*$，由[二荷纪录](../../../ising-to-o-n/work/non-gaussianity/returnpath/power.md#整迹和首达前缀的两处首交给出二荷时间上指数严格大于一)，此弱侧磁化率关于 $1/s$ 的上指数严格大于 $2/3$。
* 在 XY 的每个无磁化发散点，取 $a=1$，有 $\widehat\chi^{(1)}_\beta(\beta-s)\ge c s^{-1-\eta}$，某个 $\eta>0$。这里用[临界自由 XY 全格距下幂](../../../ising-to-o-n/work/xy-cft/axis/strict.md)及自由增耦合。此为旧振幅上的符号核，不等同于真实 XY 变温。
* 若 $M_\beta(h)\le C h^\alpha$，(4) 给 $\widehat m^{(a)}_\beta(\beta+s)\le C s^{2\alpha/(1+\alpha)}$。取 $h=s^{2/(1+\alpha)}$ 即得。对全部 $N\ge3$ 可用[无磁化端点估计](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)，故右边可取 $C_\gamma s^\gamma$，任意 $\gamma<7/71$。对 $N=3,a=1$ 可与[冻结有序下幂](../resample/order.md#结论)合用。

## 任意旧边界的一份表

仍设 $\beta\in\mathcal D_N$ 且 $m_*=0$。取[任意外界冻结盒下界 (1)](../resample/box.md#结论)允许的 $0<\zeta<\theta/6$。在 $Q_R$ 内按 $\beta$、任意确定外自旋抽记录。存在 $c_1,\epsilon>0$，使得以至少 $1-\exp(-c R^{2+\epsilon})$ 的概率，所有整数 $1\le l\le R^\zeta$ 以及全部
$$
                         t\ge\beta-c_1 l^{-3/2}
$$
在这同一张表上都有 $\chi_{Q_R}^r(t)\ge c X_l$ 和 $M_{Q_R}^r(t,h_l)\ge c h_l X_l$。确实，所引盒证明在原温度给出 $P_{Q_R}^r(\beta,h_l)\ge c l^{-3}$。对每个 $l$ 只用 (1) 比较最小的 $t$，令该次 $Z\le c' |Q_R|l^{-3}$。因外界密度只付 $e^{C R^2}$，至少一个 $l$ 失败的概率按并集上界至多 $R^\zeta \exp(C R^2-c'|Q_R|R^{-3\zeta})$，仍是所需的小量。取 $c_1,c'$ 充分小，平方根下界保留固定比例，再用冻结图的增耦合单调性。最后用压强的凸性及零场的二次上界。这里的结论是冻结自由盒的体平均，未限制原边界取向。
