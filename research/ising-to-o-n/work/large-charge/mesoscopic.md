# 近线性荷谱、中性隙与全格二点的接触项

在题设三维临界 XY 上，记 $G$ 为全格自由点积，
$X_d=\sum_{x\in[-d,d]^3\cap\mathbb Z^3}G(x)$，$T_*=\max_{1\le j\le R}\mathcal T_j$。
只用题设自由截面 $B_R$ 的零场转移，令
$$
 m=E_1(R),\quad \delta=\min(1,\Delta_{0,+}),\quad D=\delta/m,\qquad
 F_R=\sqrt{(1+T_*)\log(2+T_*)}.
$$
其中 $\Delta_{0,+}$ 是与真空正交的中性角反射偶空间的最低相对能量。这里的 $m$ 与齐次正场质量不同。

## 结论

固定 $A\ge1$，取[谱权压低 (2)](residuegap.md)的固定整数 $q_0>2A$。设
$$
                        E_{q_0}(R)\le A q_0 m .
$$
则对所有 $1\le u\le d\le R/64$ 有
$$
 \boxed{\quad
 1-\frac{X_u}{X_d}\le C_A\left[
 \frac{d}{R}\sqrt{(1+T_*)\log(2R/d)}
 +\frac{d^2}{R^2}(1+T_*)+e^{-c_A\delta u}+e^{-c_A D}
 \right].\quad}                                                       \tag{1}
$$
特别地，若刚度无界，在[纪录谱窗](../lee/spectrum.md)给出的纪录 $T=T_*$ 上进一步假定 $\liminf Rm>0$，则 $Rm$ 上下有界，且存在固定的 $A,q_0$ 使前提成立。若还有
$$
              R\delta/F_R\longrightarrow\infty ,
$$
则在**所有**满足 $1/\delta\ll d\ll R/F_R$ 的中间尺度上，对每个固定 $a>0$ 有
$$
             X_{\lfloor ad\rfloor}/X_d\longrightarrow1 .                \tag{2}
$$
这里 $\ll$ 在极限条件中表示比值趋零。因此规范化二点测度只剩原点的接触项。反之，若全格满足某个固定 $0<\lambda,\eta<1$ 的 $X_{\lfloor\lambda d\rfloor}\le(1-\eta)X_d$ 对全部大 $d$ 成立，则在上述 $Rm$ 离零的近线性纪录上必有
$$
              \Delta_{0,+}\le C\sqrt{(1+T)\log(2+T)}/R .                \tag{3}
$$
此处不假定二点指数存在。尚未排除 (2) 或证明非退化条件。估计把一个截面内的大中性隙与同一温度的**三维全格**小盒联系起来。

## 自由端配分的代价由已见过的曲率控制

沿用[中心二点差](plan2.md)的记号，矩形横截面 $B$ 上 $q_n(B)$ 为两端普通积分时，长度 $n$ 的对数配分扣除首投影项后的余量。令 $s_n$ 为两固定端曲率的单位面积极限。对 $r=2^jR,\ j\ge0$，有
$$
 1+\max_{B\subset[-4r,4r]^2} q_{\lfloor r/4\rfloor}(B)
 \le 1+C r^2 s_{\lfloor r/4\rfloor}
 \le C 2^j(1+T_*).
$$
首步见[自由延伸的交比 (2)](../walsh/finite/route/free.md)，把左右延伸依次换成固定角端。末步先对 $n_0=\lfloor R/4\rfloor$ 用[固定端分片](rim.md)，得 $s_{n_0}\le CT_*/R^2$。再用[中间层锁定](slab.md)所得 $1/s_n$ 超可加及 $\lfloor 2^jR/4\rfloor\ge2^j n_0$。小 $R$ 可放大常数。故[小盒比较 (1)](plan3.md)中的 $A_R\le C\sqrt{1+T_*}$，只须使用半径至 $R$ 的历史。

记 $Q_d=[-d,d]^3\cap\mathbb Z^3$，$M_d=|Q_d|^{-1}\sum_{x\in Q_d}s_x$。在无限长自由柱的平稳态中记期望为 $\langle\cdot\rangle_B$。由 $Q_R$ 包含于柱内，增边给
$$
 0\le \langle|M_d|^2\rangle_\infty-\langle|M_d|^2\rangle_B
 \le C\,\frac{X_d}{d^3}\left[
 \frac{d}{R}\sqrt{(1+T_*)\log(2R/d)}
 +\frac{d^2}{R^2}(1+T_*)\right].                                      \tag{4}
$$
这里用了 $\langle|M_d|^2\rangle_\infty\asymp X_d/d^3$。增边比较还对每一有序点对成立，因而可只保留差值中的部分点对。

## 同一个横向平均的时间尾

令 $f$ 为 $[-d,d]^2$ 的均匀概率，$Z_f=\sum_x f_x e^{\mathrm i\omega_x}$。写
$$
 g(t)=\langle Z_f\psi_0,(K_R/\lambda_0)^t Z_f\psi_0\rangle,\qquad
 a_1=\langle\psi_1,Z_f\psi_0\rangle .
$$
$\psi_0,\psi_1$ 为 Fourier 系数正的单位首向量。对 $1\le s\le d$ 有
$$
 \sum_{t=s}^{2d}g(t)\le
 C_A\left(e^{-c_A\delta s}+e^{-c_A D}\right)\sum_{t=0}^{2d}g(t).        \tag{5}
$$
为证，固定只依赖 $A,q_0$ 的充分大偶数 $k$，使[谱权压低 (4)](residuegap.md)的结论累加会给出 $E_{q_0}>A m q_0$。当 $k^2m>1/2$ 时 $D\le2k^2$，(5) 平凡。否则取 $l=2\lceil1/(2k^2 m)\rceil$，所引充分条件必须失败，故
$$
                   a_1^2\le C_A e^{-c_A D} g(l).
$$
关键是该论证直接适用于所选 $f$。一荷首项在左边的和至多为
$C_A e^{-c_A D}\min(2d+1,1/m)g(l)$，而 $g$ 递减且 $l\asymp_A1/m$，所以不超过 (5) 右边的第二部分。其余谱能量至少为 $\delta/2$，见[非首投影比较](distinct.md)，在 $t$ 处贡献至多 $e^{-\delta t/4}g(\lfloor t/2\rfloor)$，求和得 (5)。没有近线性假设时，整个谱都可用 $m$ 作下界，故 (5) 的括号可无条件替换为 $e^{-ms/2}$。

## 从时间尾到全格测度

只保留 (4) 中第一坐标相差至少 $s=\lfloor u/3\rfloor+1$ 的有序点对。全格项至少为
$$
 \frac{c}{d^3}\sum_{z\in Q_d,\ |z_1|\ge s}G(z)
 \ \ge\ \frac{c'}{d^3}(X_d-X_u).
$$
第一步用 $|Q_d\cap(Q_d+z)|\ge(d+1)^3$，第二步用立方对称及 $Q_d\setminus Q_u$ 中至少一个坐标绝对值超过 $u$。柱内相应项至多为 $C d^{-1}\sum_{t=s}^{2d} g(t)$。另一方面逐点增边及[全格粗倍增](../infrared/scale.md)给 $\sum_{t=0}^{2d}g(t)\le C X_{2d}/d^2\le C'X_d/d^2$。合并 (4)–(5) 即证 (1)。同一式中将两个指数项之和换成 $e^{-mu/6}$ 时可去掉近线性假设。临界性用于全格两尺度红外比较、中心小盒引理和原题纪录的选取。时间无穷极限对每一固定自由截面先取，$k,q_0$ 均不随横截面变化。

若 $d F_R/R\to0$，写 $x=d F_R/R$，(1) 首项至多为 $C x\sqrt{1+\log(1/x)}$，第二项也趋零。取 $u=\lfloor a d\rfloor$，$0<a<1$，便得 (2)，$a>1$ 时将大盒与小盒角色交换。因此 $X_d^{-1}\sum_z G(z)\delta_{z/d}$ 在紧支撑连续测试上收敛到单位点质量，二点函数按单分量计时再乘 $1/2$。若有上述非退化条件而 (3) 不成立，可取比值发散的子列。由 $T\le C R$ 知 $R/F_R\to\infty$，故截断到 $\delta\le1$ 后比值仍发散。取 $d$ 为 $1/\delta$ 和 $R/F_R$ 的几何平均向下取整，(2) 即与非退化矛盾。此论证在刚度无界时尚未处理 $Rm\to0$ 的分支，也没有排除与 (3) 一致的中性谱。
