# 任意实质量的 GG 磁通窗有整密度

**研究推导，待复核。** 使用[原 GG 的共同处方](../gauge/unique.md#结论)，固定 $\kappa,d,e$，$d>0$ 充分小，$e>0$ 充分小。物理质量平方增量 $t$ 只要求 $t\ge -T_0$，$T_0<\infty$ 预先固定。先送热力学和格距，可取任一周期连续聚点。无需目标 $t$ 有隙。取实光滑紧支向量 $F_1,\ldots,F_k$，模梯度线性无关，写
$$
        Z_L=(J(F_j(\cdot/L)))_{j=1}^k,\qquad
                 \phi_L(u)=E_0 e^{i u\cdot Z_L},
$$
下标 $0$ 为无荷。

## 结论

对每个预先固定的 $1<p<6/5$，有 $c_p>0$ 使
$$
 \boxed{\quad
         0<\phi_L(u)\le
             \exp\{-c_p\min(L|u|^2,L^{3-p}|u|^p)\},
                         \qquad u\in\mathbb R^k,\quad L\ge1 .
        \quad}                                                    \tag{1}
$$
还可在 $|u|\ge L$ 使用下文的含对数上界 (5)。常数可依赖 $T_0,e$ 和窗组，不依赖 $t$ 的上端。任一同列[带荷归一概率](../current/unique.md#结论)及任一实线性磁通倾斜下，特征函数的模仍用 (1) 上界。因而每份这样的联合磁通读数有密度，且密度延拓成 $\mathbb C^k$ 上的整函数。每一方向的密度在实轴上严格正，多元密度也在整个实空间严格正。

这给[任意多项式频段](bandpass.md)以外的尾。要点是比较到更负的质量，在长度单位变换后只用**同一个小物理电荷区**的一致估计。比较用的质量虽可随 $u,L$ 改变，每次仍在固定的物理数值取两次极限。

## 一份弱耦合的共同频段

先在一个参考模型作估计。用 $b$ 记其最粗间距，后面固定 $b=d$，$e'$ 为物理电荷，$g'=e'\sqrt b$，$\ell'=-\log g'$。要求参考模型满足[负质量重标后的共同有隙条件](../diagonal/segment.md#停在较细高度)。包括同一气体余量、固定最粗尺度和一致的平移协变真面极限。取
$F=\sum v_j F_j$，$|v|=1$，$D$ 为参考物理长度。写 $J'$ 为参考磁通，$Y_D=\mathcal B_0 F_D$ 为[末层帐篷阶梯测试](corridor.md#平移所有粗格原点)，网距 $b$。以下常数均对充分小 $g'$ 一致。

有 $D_0<\infty$ 使
$$
       \operatorname{Var}J'(F_D)\ \asymp\ (g')^2D,\qquad
       \operatorname{Var}J'(Y_D)\ \asymp\ (g')^2D
                              \qquad(D\ge D_0).                   \tag{2}
$$
由[共同低频系数的界](../gauge/axis.md#低动量二次系数严格为正)及[统一参考参数](../diagonal/uniform.md#用两只固定时间窗读全动量误差)，$\chi'\asymp(e')^2$，$\chi'_2\le C_b(e')^2$，只需参考的有界轨道及统一谱隙。单位方向的旋度平方积分有正下界。故第一式从二点谱展开得到。第二式用 $\|P_T(Y_D-F_D)\|_2\le C_F D^{-1/2}$，配 Maxwell 上界。

令 $w\in\mathbb R$，末格表幅度 $O_b(|w|)$，单步变化至多 $C_b |w|/D$，支撑站数 $O_b(D^3)$。先送每层体积，把 (5) 中用到的 $M^{-1}$ 项去掉。按[好键因子 (5)](gas.md#取回单个好键的弱耦合因子)，当 $g'(\ell')^4|w|/D$ 充分小时，
$$
   \log E e^{i w J'(Y_D)}
        \le -c_b (g')^2 D w^2
                         + C_b (g')^4(\ell')^{16} w^4/D .
$$
因此在 $|w|\le c D/(g'(\ell')^8)$ 内，取 $c$ 小，右边仍至多 $-c'_b(g')^2D w^2$。换回真实窗时[平方根连续性 (3)](corridor.md#虚源的凸函数)只付 $C_b g'|w|/\sqrt D$，增大 $D_0$ 后有
$$
            E e^{i w J'(F_D)}\le e^{-c''_b(g')^2D w^2}
                \quad\left(D\ge D_0,\quad
                         |w|\le \frac{c D}{g'(\ell')^8}\right).
                                                                    \tag{3}
$$
此步没有对大幅度相位先作未归一的误差相加。

## 增加参考质量的绝对值

取 $\lambda=5^j\ge1$。在原最细格将物理增量取到
$t'=4\kappa(1-\lambda^2)$，使 $t'\le-T_0$。由[同一反项上停在较细高度](../diagonal/segment.md#停在较细高度)，在长度单位扩大 $\lambda$ 后，最粗参考间距 $b=d$，最细间距 $\lambda\epsilon=d5^{-(N-j)}$，$e'=e/\sqrt\lambda$，$g'=g/\sqrt\lambda$，$\ell'=\ell+\frac12\log\lambda$，$g=e\sqrt d$。轨道符合上述条件，允许 $j$ 任意大而固定，原真空 $t$ 的选列只需追加这份参考聚点。反项相同，最细两组权只差质量平方。由[实相位质量序](../gauge/order.md#有限环面)和[真实单位换算](../diagonal/range.md#传回层律和物理单位)，令 $v=u/|u|$ 得
$$
         \phi_L(u)\le E e^{i w J'(F_D)},\qquad
                        D=\lambda L,\quad w=|u|/\lambda .
$$
所需条件及结论为
$$
  \lambda L\ge D_0,\qquad
  \frac{|u|}L\le\frac{c\lambda^{5/2}}{g(\ell+\tfrac12\log\lambda)^8}
      \quad\Longrightarrow\quad
       \phi_L(u)\le \exp[-c' g^2 L |u|^2/\lambda^2].
                                                                    \tag{4}
$$
特别 $\lambda$ 在每个有界比值 $|u|/L$ 段可固定取得，不产生关于 $L$ 的额外损失。对 $r=|u|/L\ge1$，可取一枚五次幂使
$$
                 \lambda\asymp (1+r)^{2/5}
                              (\log(2+r))^{16/5},
$$
起始倍数依赖 $T_0,d,e$ 及窗组。因为 $\log\lambda\le C+\log C_{\rm start}+C\log(2+r)$，足够大的起始倍数使 (4) 同时成立。故
$$
        \phi_L(u)\le
          \exp\!\left[-c'' L^{9/5}|u|^{6/5}
                                 (\log(2+|u|/L))^{-32/5}\right]
                            \quad(|u|\ge L).                       \tag{5}
$$
这就给 (1)。严格正性用无荷角表示的 Jensen 界。无论 $t$ 处是否可微，都可直接在实现目标聚点的同一列有限环面作质量序。若所选的偶周期并非参考容许倍数，参考层的局部真面律由[冻结层唯一性](../diagonal/freeze.md#结论)及[负质量重标](../diagonal/segment.md#停在较细高度)识别到同一份律。

## 密度和外荷

[实倾斜下的 Gram 比较](../current/gram.md#同一正型的三个读法)用同一无荷 $\phi_L$，故 (1) 控制所有题述特征函数的模。$p>1$ 使反演积分在任意复紧集上连同各阶导数绝对一致收敛，给整密度。无荷密度在原点正，因为无荷特征函数严格正。一份带荷或改权密度至少有一处为正，由[正核两点式 (4)](../current/gram.md#同一正型的三个读法)沿任意方向按足够小的固定步长递推，得全部实点严格正。

固定任意正的 $L<1$ 时也有整密度，可把 $F_j(\cdot/L)$ 当成新的固定窗在长度一使用。没有要求小 $L$ 的常数仍按 (1) 一致。
