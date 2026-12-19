# 软场不足时慢谱必须带有的质量

取三维临界最近邻 XY，$T=\mathcal T_R$ 是标准柱长 $2R+2$、横截面 $[-4R,4R]^2$ 自由侧壁的固定端角曲率。全格齐次场 $h>0$ 的自由极限中写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \chi=\sum_x K_h(x),\quad A=h^2\chi,\quad
 V_h(t)=h^2\sum_x K_h(x)(1-\cos(tx_1)).
$$
按[正场轴向平面谱](../lee/goldstone.md)记 $\pi_h$ 为 $[0,1)$ 上的概率测度，使
$$
 \frac1\chi\sum_{x_1=n} K_h(x)=
 \int\frac{1-r}{1+r} r^{|n|}\,d\pi_h(r).
$$
称 $a=-\log r$ 为谱中的质量参数，允许 $a=+\infty$。$a$ 的本性下确界是横向核的轴向指数矩收敛半径 $m_T(h)$。全格读数先固定场取极限。

## 结论

令 $R$ 充分大，设 $\mathcal T_j\le C_0 T$ 对 $R/512\le j\le R$ 成立，尤其允许取纪录半径。置
$$
 h_* = \sqrt T/R^2,\qquad
 L=T\min\{1,h/h_*\},\qquad S=\sqrt{T/L}.
$$
有只依赖模型和 $C_0$ 的常数 $c,C>0$，对每个 $h>0$，
$$
 \boxed{\quad R^3 V_h(1/R)\ge cL
 \quad\text{或}\quad
 A R^3\,\pi_h\{a\le CS/R\}\ge c T e^{-CS}.\quad}                      \tag{1}
$$
第二支还给出对所有 $b\ge0$ 同时成立的下界
$$
 h^2R^3\sum_{x_1\ge bR}K_h(x)\ge c T\exp[-C(1+b)S].                   \tag{2}
$$
特别地，当 $0<h\le h_*$ 且 $m_T(h) R>C\sqrt{h_*/h}$ 时，
$$
 \boxed{\qquad R^3 V_h(1/R)\ge c h R^2\sqrt T.\qquad}                \tag{3}
$$
[单频率估计](frequency.md)此时给 $c h^2R^4$，比值的增益为 $h_*/h$。若单频率读数达不到 (3)，(1) 不只要求有小的指数质量，还要求对应部分的谱权不太小。两支可以同时成立。

## 不截掉虚扭角的大小

记
$$
 \mathcal C_h(s)=h^2\sum_x K_h(x)
 \left[\cosh\!\left(s\min\{1,|x_1|/R\}\right)-1\right],\qquad s>0 .
$$
即使 $s>Rm_T(h)$，这个量也有限。先证明存在常数 $C_1\ge1$ 使所有 $s\ge1$ 满足
$$
 s^2 L\le C_1\left[T+R^3\mathcal C_h(C_1s)\right].                    \tag{4}
$$

仍以 $u,v$ 表示两个固定端在内层的等效硬场。为使横向各点等价，给原柱增添横向闭合边形成方环面。在中央相邻两层各点置软场 $w_i=h R^3/(2B)$，$B=(8R+1)^2$。设
$$
 D=\mathsf T(u,w)+\mathsf T(v,w),\qquad
 \mathsf T(a,b)=a^{\mathsf T} K_{a+b} b ,
$$
其中两个读数均取完整环面柱的全部普通边，各自只保留所写标签。由[切口插值](frequency.md)实际有
$$
 D\ge cL.                                                             \tag{5}
$$
具体地，切口两层之间每边赋共同强度 $t\in[0,\beta_\chi]$。令 $K$ 取三组场 $u+v+w$，写 $F(t)=u^{\mathsf T}Kv$。新增软场接到标签 $v$，再用横向核随场下降，有 $F(\beta_\chi)\ge T-D$。全程有 $w^{\mathsf T}K(u+v)\le D$，因可分别去掉另一硬端再补齐普通边。故在切口两层逐点有 $[K(u+v)]_i\le 2D/(hR^3)$。由[双端导数界](derivative.md)，
$$
 T-D\le F(\beta_\chi)-F(0)\le C B [D/(hR^3)]^2 .
$$
在 $D<T/2$ 时解出 $D\ge c hR^2\sqrt T$，否则 (5) 直接成立。

另一方面，对 $d=\lfloor R/256\rfloor,8\lfloor R/256\rfloor$ 中任一半径，用[软硬两侧反射 (7)](arm.md)比较 $Q_d$ 内强度不超过 $h$ 的软块与 $Q_{4d}$ 外固定的硬端。记其相对曲率为 $D_d$。硬端及其镜像的对齐增压至多 $C T$。软块及镜像的对齐增压至多常数倍的相对曲率，由该文 (5) 得出，其本身也至多虚角 $2s$ 增压的常数倍。故
$$
 s^2 D_d\le C T+C\sum_{j=1}^6 L_j(2s),
$$
$L_j(2s)$ 是该文第 $j$ 个方向那对软块在相对虚角 $2s$ 下的对数配分比。给两块分别取速度 $1,0$，用支撑在 $Q_{7d}$ 的函数 $f\in[0,1]$ 延拓，Lipschitz 常数至多 $1/d$。先把场补至齐次 $h$，再用[纯虚源相位上界 (1)](../lee/screen.md)，在大盒取自由极限即得
$$
 L_j(2s)\le \tfrac12 h^2\sum_{x,y}K_h(x)
      [\cosh(2s(f(y+x)-f(y)))-1]
 \le C R^3\mathcal C_h(C s).
$$
最后对每个 $x$ 至多 $C R^3$ 个 $y$ 贡献，差的绝对值至多 $C\min(1,|x|_\infty/R)$，再用立方对称。这里先固定 $s,R,h$，正场指数衰减使极限与尾和合法。

[任意集中场的补场比较](budget.md)将上述上界传到 $D$。回顾做法，切口分成有界多片，每片置于半径 $d=\lfloor R/256\rfloor$ 的盒中，在 $Q_{32d}$ 外锁到一个硬标签。内部补 $h\mathbf1_{Q_{8d}}$。补场本身的曲率用 $8d$ 那一式。原片的每单位软场所乘硬响应先去掉原软场，再用包含该点的平移 $Q_{4d}$ 缩盒并平均，至多为半径 $d$ 那一式的曲率上界除以 $h|Q_d|$。因为 $\sum w_i=hR^3$，且 $32d$ 小于环面半周长，故 $s^2 D\le C[T+R^3\mathcal C_h(C s)]$。代入 (5) 得到 (4)。

## 从截断角代价读慢谱

取 $s=K S$，其中固定 $K$ 足够大，使 $s^2 L=K^2T\ge 2C_1 T$。由 (4) 得
$$
 R^3\mathcal C_h(C_1s)\ge c s^2 L .                                   \tag{6}
$$
对 $a\ge 2 C_1s/R$ 的单个谱分量，记 $N$ 的分布为上面的双侧几何分布，$r=e^{-a}$，$\lambda=r/(1-r)^2$。令 $u=C_1s/R$。去掉截断后有
$$
 \mathbb E[\cosh(uN)-1]
 =\frac{2r(\cosh u-1)}{(1-r e^u)(1-r e^{-u})}.
$$
对于 $0<u\le1$，两项分母分别至少为 $(1-r)/2$ 和 $1-r$，故此式至多 $C u^2\lambda$。同时 $\lambda\le a^{-2}\le 1/(4u^2)$，所以
$$
 u^2\lambda\le C s^2\,
   \frac{4\sin^2(1/(2R))\lambda}{1+4\sin^2(1/(2R))\lambda}
 = C s^2\,\mathbb E[1-\cos(N/R)] .
$$
对 $u>1$ 不必使用此比较。原题关注小场时也可能有任意大的 $s$，此时单凭谱质量位于 $a\le 2u$ 未必足够，现单独处理。图上的单格响应有一致局部下界，具体地对 $h\le1$，
$$
 K_h(ne_1)\ge c_2 e^{-C_2 n}\qquad(n\ge1).
$$
只保留[横向开路](deletion.md)中的直线路径即可，因为每个标记削弱时的配分比至少为 $e^{-1-6\beta_\chi}$。因此当 $u>1$ 且 $h<h_*$ 时，在 $N=\lceil bR\rceil$ 处直接得到 (2)，因 $h^2 R^3=T/(R S^4)$ 且 $S\ge c R$。对于 (1) 的谱权，取 $n=R$ 并分离 $a>C_3$ 的部分，其贡献至多 $\chi e^{-C_3R}$。为允许 $h$ 任意小，改取
$$
 n=R+\lceil \log_+\chi\rceil.
$$
当 $C_3>C_2+2$ 且 $R$ 足够大时，仍有 $\chi\pi_h\{a\le C_3\}\ge c e^{-C_2 n}$。由 $\chi\le1/h$、$T\ge c_*>0$，得 $n\le C(R+\log(2S))\le C'S$。代入 $h^2 R^3=T/(RS^4)$ 得 (1) 第二支。这里 $T\ge c_*$ 用了[临界串联](../lee/series.md)。$u>1$ 时自动有 $h<h_*\le1$，后者由 $T\le C R$ 及 $R$ 足够大得出。

余下 $u\le1$ 时，对 $a<2u$ 的分量保留截断后只用 $\cosh(C_1s)-1\le e^{C_1s}$。因此
$$
 R^3\mathcal C_h(C_1s)
 \le C s^2 R^3 V_h(1/R)+e^{C_1s} A R^3\pi_h\{a<2u\}.
$$
结合 (6) 和 $s^2L=K^2 T$ 得 (1)。最后，$a\le CS/R$ 的分量给 $N\ge\lceil bR\rceil$ 的概率为 $r^{\lceil bR\rceil}/(1+r)\ge \tfrac12 e^{-C(1+b)S}$，故第二支推出 (2)。这一步也适用于 $u>1$。

除极小场的粗界外，证明使用普遍的有限图比较和正场谱。尚未排除临界点存在这些有小权重的慢谱，也未取得第一个分支所需的单频率上界。
