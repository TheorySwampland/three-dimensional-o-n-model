# 任意阶层磁化矩与相邻格层的场强分配

取[时间键的高斯表示](commutator.md)的记号，三维最近邻铁磁 XY 的真实层传递为 $P=K_R/\lambda_0$，侧壁自由，$\Pi_E=\mathbf1_{[0,E]}(-\log P)$。写 $A_f=\sum_x f_x e^{\mathrm i\omega_x}$，$f$ 可为复权。全格齐次场 $h$ 下单位体积增压记为 $p(h)$。下文各 $\ell^p$ 范数用计数测度。

## 全部能量和全部阶数

若固定 $\beta>0$ 有
$$
 p(h)\le C_0 h^\sigma,\qquad 1<\sigma\le2,
 \qquad a=2-2/\sigma ,
$$
则存在仅依赖 $\beta,C_0,\sigma$ 的常数，使任意 $R\ge1$、$E\ge0$、整数 $k\ge1$ 满足
$$
 \boxed{\displaystyle
 \|A_f^k\Pi_E\|^{2/k}
 \le C\left[
 k^{2a/(1+a)}\|f\|_2^{2a/(1+a)}\|f\|_\sigma^{2/(1+a)}
       + E^a\|f\|_\sigma^2\right].}                                    \tag{1}
$$
由于 $p(h)\le h$，仅对小场假设幂次上界也可以。下文另给出不使用此假设的指数矩式 (3)。投影在全部输入态上取范数，输出端保留所有能量。因 $A_f$ 是乘算子，(1) 等价于对所有带内单位向量 $v$ 的层角分布 $|v(\omega)|^2d\omega$ 控制 $|A_f|$ 的 $2k$ 阶矩。

在 $\beta=\beta_\chi$，若附加[二阶矩体积](../lee/volume.md) $Q(h)=hM(h)\xi(h)^3$ 在零附近有界，$\xi$ 是横向二阶矩长度，则可取 $\sigma=6/5$、$a=1/3$，得到
$$
 \boxed{\displaystyle
 \|A_f^k\Pi_E\|^{2/k}
 \le C\left[\sqrt k\,\|f\|_2^{1/2}\|f\|_{6/5}^{3/2}
                     + E^{1/3}\|f\|_{6/5}^2\right].}                    \tag{2}
$$
特别地，支撑点数至多 $d^2$ 时，右边至多
$C d[\sqrt k+(E d)^{1/3}]\|f\|_2^2$。若取真空 $E=0$，对边长 $d$ 的方片，临界红外界和复 Wick 上界给出的通常系数为 $C k d$，这里在额外假设下将 $k$ 降至 $\sqrt k$。若取刚度纪录处 $E=E_j(R)$、$1\le j\le\mathcal T_R$，则可代入 $E d\le C j d/R$，见[单侧投影](commutator.md)末段。两种情形均无需限制 $k$ 与尺寸或荷数的相对大小。

## 无条件的有限步指数矩

令 $F=\operatorname{Re} A_f$，$V(s)=\sum_x p(s|f_x|)$，$L(t)=\log\|e^{tF}\Pi_E\|$。对 $t\ge0$，
$$
 \boxed{\quad
 L(t)\le\min\left\{\tfrac12[E+V(2t)],  \inf_{n\in\mathbb N,\ n\ge1}
  n\left[E+\frac{t^2\|f\|_2^2}{2\beta}+V(t/n)\right]\right\}.\quad}       \tag{3}
$$
此外 $L(0)=0$，$L$ 凸。凸性是对固定带内单位向量 $v$ 由 Hölder 得到 $\log\|e^{tF}v\|$ 的凸性，再对 $v$ 取上确界。

用[正场的传递范数及棋盘比较](band.md)得
$$
 \|e^{s F/2}P e^{s F/2}\|\le e^{V(s)}\qquad (s\ge0).
$$
这一步允许各 $f_x$ 有不同相位，因在时间周期柱的 Fourier 求和中取绝对值，只会把层外场换成 $s|f_x|$。用 $e^{tF}\Pi_E=e^{tF}P^{1/2}P^{-1/2}\Pi_E$，即得 (3) 第一个上界。负幂都只作用在截断谱上。

现取 $u\ge v\ge0$，记 $b=(u+v)/2$、$s=u-v$。则
$$
 e^{uF}P e^{-vF}
 =e^{sF/2}\big(e^{bF}P e^{-bF}\big)e^{sF/2}.
$$
由[高斯平移 (4) 的证明](commutator.md)，括号中为
$e^{b^2\|f\|_2^2/(2\beta)}C^* U_b C$，其中 $C^*C=P$，$U_b$ 酉。因此
$$
 \|e^{uF}P e^{-vF}\|
 \le e^{b^2\|f\|_2^2/(2\beta)}\|C e^{sF/2}\|^2
 \le \exp\{b^2\|f\|_2^2/(2\beta)+V(s)\}.
$$
这里同一算子同时保留了时间键平移的二次代价和每层真实的场增压。

取 $u_j=t(1-j/n)$，$0\le j\le n$，从左至右依次相乘，
$$
 e^{tF}\Pi_E=
 \left(\prod_{j=1}^n e^{u_{j-1}F}P e^{-u_j F}\right)P^{-n}\Pi_E .
$$
每一步 $b\le t$、$s=t/n$，最右因子范数至多 $e^{nE}$。得到 (3) 第二项。这一证明只在整数层传递上均分场强。

## 优化步数并照顾单步区域

设 $f\ne0$，$t>0$，写 $B=\|f\|_2$、$N=\|f\|_\sigma$、$D=E+t^2 B^2$。在幂次上界下将证
$$
 L(t)\le C tN D^{a/2}
 \le C\big[tN E^{a/2}+t^{1+a}N B^a\big].                             \tag{4}
$$
若 $t N\le E^{1/\sigma}$，令 $t_0=E^{1/\sigma}/N$。由 (3) 第一项与凸性，
$L(t)\le(t/t_0)L(t_0)\le C t N E^{1-1/\sigma}$。
若 $E^{1/\sigma}<tN\le D^{1/\sigma}$，直接由第一项得
$$
 L(t)\le C(tN)^\sigma\le C tN D^{1-1/\sigma}.
$$
最后若 $tN>D^{1/\sigma}$，取 $n=\lceil tN/D^{1/\sigma}\rceil$，有 $V(t/n)\le C D$。第二项给
$L(t)\le C nD\le C tN D^{1-1/\sigma}$。
三种情形均有 $1-1/\sigma=a/2$。当 $E=0$ 时第一种情形自动略过。单步上界避免了最优实数步长小于一时额外支付 $t^2B^2$。

## 从指数矩到任意幂

选足够小的固定 $c>0$，取
$$
 t=c\min\left\{\frac{k}{N E^{a/2}},             \left(\frac{k}{N B^a}\right)^{1/(1+a)}\right\},
$$
$E=0$ 时首项按无穷大计。由 (4)，用相同 $t$ 对 $F,-F,\operatorname{Im} A_f,-\operatorname{Im} A_f$ 均有 $L(t)\le k$。对任一实数 $x$，
$$
 |x|^{2k}\le (k/(et))^{2k}\big(e^{2tx}+e^{-2tx}\big).
$$
对每个带内单位向量以对应层角分布积分，再用 $|A_f|^{2k}\le 2^{k-1}(|F|^{2k}+|\operatorname{Im}A_f|^{2k})$，得 $\|A_f^k\Pi_E\|^{2/k}\le C(k/t)^2$。代入 $t$ 即为 (1)。

最后，$\beta_\chi$ 处从 $Q$ 有界到 $p(h)\lesssim h^{6/5}$ 用到了临界全格红外上界与 Ward 等式，详见[单侧投影](commutator.md)。代入 (1) 得 (2)。本文没有推出 $Q$ 的先验界，也没有从层磁化矩上界推出扇区最低能量的超线性增长。
