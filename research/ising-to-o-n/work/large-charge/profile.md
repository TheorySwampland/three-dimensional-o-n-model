# 到自由侧壁的距离权与一荷首投影

取三维零场最近邻铁磁 XY 的 $\beta_\chi$。在[零场改换终点](passage.md)的证明中，无需丢弃侧壁附近的首次到达，只要改变比较所用的终点分布。结果是对 $B_R=[-4R,4R]^2$ 的真实自由侧壁传递算子有
$$
 \boxed{\displaystyle E_q(R)\ge
   \frac{c|q|}{R^{7/4}\sqrt{\log(2R)}}\quad
       (R\ge1,\ q\in\mathbb Z).}                                        \tag{1}
$$
常数只依赖模型。与单纯的虚角平摊下界 $c q^2/R^2$ 可取最大，增益区间扩到 $1\le |q|\ll R^{1/4}/\sqrt{\log(2R)}$。式 (1) 在固定荷时仍损失 $R^{3/4}\sqrt{\log(2R)}$。

## 适用于任意终点权的估计

写 $m=E_1(R)$，$a_x=\langle\psi_1,e^{\mathrm i\omega_x}\psi_0\rangle$，$a_*=\max a_x$，$S=\sum a_x^2$，首向量归一化且 Fourier 系数非负。记无限自由柱的点积为 $G$，全格点积为 $G_\infty$。设 $b_k$ 是任意非负可和序列，满足
$$
 G((-k,x),(0,i))\le b_k\qquad (k\ge1,\ x,i\in B_R).
$$
任取非负 $f$ 定义于 $B_R$，有
$$
 \boxed{\displaystyle
 \min_{i\in B_R}\sum_{y\in B_R}G((0,i),(0,y)) f_y
 \le C a_*\Big(\sum_{y\in B_R}a_y f_y\Big)
                   \Big(1+S\sum_{k\ge1}b_k\Big).}                         \tag{2}
$$

为明确首达点与终点权的关系，仍取 $u_0=(-N,o),v=(N,o)$ 的有限自由柱开路，$\tau$ 是首达零层的步，$i$ 为首达点，$p^\alpha,z_\alpha$ 为跳步前的削弱参数和位置，$k_\alpha$ 为到零层的时间距离。先固定 $R$，使柱两端趋于无穷，再送 $N\to\infty$。由[访问次数 (4)–(5)](passage.md)，同样的可和支配给
$$
 \limsup\mathbb E_{u_0v}\sum_{\alpha<\tau} b_{k_\alpha}
       \le C S\sum b_k .
$$
取 $W=C_1(1+S\sum b_k)$，$C_1$ 足够大，保留权重和不超过 $W$ 的记录即可使概率至少为一半。记 (2) 左端为 $D_f$。若 $D_f>0$，由有限层点数及自由穷竭，有限柱取足够长时，每个 $i$ 的初始读数都至少为 $D_f/2$。沿每条保留记录用[单点删减 (3)](deletion.md)，得到
$$
 D_f/2\le U_f(p^\tau,i)+
             C\sum_{\alpha<\tau} b_{k_\alpha}U_f(p^\alpha,z_\alpha),
 \qquad U_f(p,z)=\sum_y f_y p_yG_p(z,y).
$$
这里 $y$ 均在零层，首达前及刚首达时有 $p_y=1$。将本步纳入总权尚未超过 $W$ 时才计入此步。按[改换终点 (7)–(8)](passage.md)，每个前段的原后缀总权至多为
$e^{-Nm}(a_o a_*+o_N(1))$。改用终点 $y$ 后，每条到达 $y$ 的完整路至多读出一次首达和总量 $W$ 的较早权重。乘 $f_y$ 求和，得
$$
 \tfrac14 D_f G_{\mathbf1}(u_0,v)
 \le C e^{-Nm}(a_o a_*+o_N(1))(1+W)
           \sum_y f_y G_{\mathbf1}(u_0,y).
$$
按上述次序取极限即得 (2)。$f$ 可依赖于 $R$ 和无限柱的确定性数据，不能按各条路的首达位置另行挑选。

## 每个首达点都给出下界

令 $d(x)=1+\operatorname{dist}_\infty(x,\partial B_R)$，边界取最外一圈格点。取
$$
 f_y=d(y)^{-1/2}.
$$
设 $C_0$ 为[有限自由盒 (1)–(2)](slide.md)中的整数。若 $d(i)\ge 4C_0$，以 $(0,i)$ 为中心取 $r=\lfloor d(i)/(2C_0)\rfloor$。半径 $C_0r$ 的立方盒在自由柱内。零层半径 $r$ 内诸点满足 $d(y)\le 2d(i)$，点积和至少为 $c\sqrt r$，故加权和至少为常数。若 $d(i)<4C_0$，只计 $y=i$ 即可。另一方面每种深度至多有 $C R$ 个格点，故
$$
 D_f\ge c,\qquad \sum_y f_y\le C R^{3/2}.
$$
由此有更细的首投影约束
$$
 1\le C a_*\Big(\sum_y\frac{a_y}{\sqrt{d(y)}}\Big)
                    \Big(1+S\sum b_k\Big)
 \le C R^{3/2} a_*^2\Big(1+S\sum b_k\Big).                               \tag{3}
$$

由[原格点谱估计](passage.md)有 $S\ge c$，可取 $b_k=C e^{-mk/2}/(1+k)$，$\sum b_k\le C\log(2R)$。代入 $S\le (8R+1)^2a_*^2$ 得
$$
 1\le C R^{7/2}a_*^4\log(2R).
$$
又 $a_*^2\le C m$，故得 (1) 的一荷情形。其余情形用[整数凸性](../lee/spectrum.md)。

## 对点态衰减的敏感性

两处尺度损失可以同时检测。若另有 $G_\infty(ke_1)\le C_\eta(1+k)^{-1-\eta}$，$\eta>0$，则同点谱投影在 $k=\lfloor1/m\rfloor$ 给 $a_*^2\le C_\eta m^{1+\eta}$。对不同横向点可在时间中间用 Cauchy–Schwarz 及两侧同点界（奇数长度留一步收缩），取 $b_k=C_\eta(1+k)^{-1-\eta}$。于是
$$
 E_q(R)\ge c_\eta |q| R^{-7/[4(1+\eta)]}.
$$
此推论有额外假设。无条件证明只用 $\beta_\chi$ 处的同尺度自由盒下界和全格红外上界。
