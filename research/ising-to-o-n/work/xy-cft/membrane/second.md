# 完整模对数的二次项

**研究推导，待复核。** 沿用[真图与两份光面](graphlog.md)的三维最近邻自由 XY、$\beta_\chi$ 和任一磁聚点的完整物理网。内积第二槽线性。只需有界 Lipschitz 速度，切向不要求紧支。以下识别完整模生成元的二次形式，不预设两份光面平移有共同的乘积算子域。

## 结论

记 $P=P_f^v,\ Q=P_f^q$，$H=P_1^v+P_1^q$，$K_h=K(M(hf))$。则对 $\xi\in\operatorname{Dom}H$，
$$
 \boxed{\quad
     (K_h-K_0)[\xi]
           =2\pi h\langle\xi,(P+Q)\xi\rangle
                 -4\pi h^2\operatorname{Im}\langle P\xi,Q\xi\rangle
                    +o_\xi(h^2).
    \quad}                                                         \tag{1}
$$
真差在与 $\operatorname{Dom}|K_0|^{1/2}$ 的交上读取，在其余向量上按[两侧平面上盖](graphlog.md#共同的形式域)连续延拓。写 $N_b(\xi)=\|(1+H)^b\xi\|$。余项至多 $C h^2 N_1(\xi)^2$；对 $0<\eta<1$，另有
$$
              |{\rm 余项}|
                       \le C_\eta |h|^{2+\eta}N_{1+\eta}(\xi)^2 .    \tag{2}
$$
常数只需 $f$ 的上确界及 Lipschitz 界、$\eta$。特别二次项是 $2\pi i[P,Q]$ 的形式读数。若速度改成 $f+h k$，其中 $k$ 固定有界 Lipschitz，则二次系数再加 $2\pi L_k[\xi]$。全部公式可极化。

## 因果影中多留一次幂

先设 $h>0$，$0\le f\le C$，$f$ 的 Lipschitz 常数为 $L$。在[光面包含 (6)](graphlog.md#取同时包含的两份增量)中可以同时取
$$
                   g=(f-C L^2 h^2)_+.                              \tag{3}
$$
只须重看 $0<-q<v$ 的影子。若 $z'\ge0$，则 $v\le Ch$ 给
$$
      z'\le v-\frac{(x-y)^2}{z'-q}
        < h f(x)-C L^2 h^3-\frac{(x-y)^2}{2Ch}
        \le h f(y) .
$$
中间因 $hg(x)>v>0$，最后用 $hL|x-y|-(x-y)^2/(2Ch)\le C L^2 h^3/2$。故两光面实际都能加到图下域内。$C=0$ 时结论直接。把 $g$ 换回 $f$ 时，生成元在 $\operatorname{Dom}H$ 上的作用之差至多 $C L^2 h^2\|H\xi\|$。

## 两行乘积的精确极限

沿用[图投影变换 (7)–(10)](graphlog.md#交叉项的两行相消)，$\zeta=(\xi,0)$，$D_s^\pm$ 是剖面 $hg$ 的两个增量。为下文的模群也能使用，保留任意固定实数 $\tau$，$V(\tau)=\Delta_M^{-i\tau/(2\pi)}$。记 $P_g=P_g^v,\ Q_g=P_g^q$，则
$$
 \boxed{\quad
      I_h(\tau):=
       \int_0^\infty s^{-i\tau/(2\pi)}
               \langle D_s^+\zeta,D_s^-\zeta\rangle\,\frac{ds}{s}
         =-2\pi i h^2 e^{-\tau/2}
                    \langle P_g\xi,V(\tau)Q_g\xi\rangle
                         +o_\xi(h^2).
       \quad}                                                       \tag{4}
$$
余项有 (2) 及 $C h^2 N_1^2$ 的上界，常数还可依赖 $\tau$ 的紧取值范围。只需 $0\le g\le C$，并不要求 $g$ 与 $h$ 无关。

对非负自伴 $B$ 记
$$
        T_B(l)=\frac{e^{ilB}-1}{il},\qquad T_B(0)=B .
$$
先在 $\operatorname{Dom}B$ 上取值。Parseval 在第二个 Fourier 变换的变量上把 $r$ 换成 $r+\tau$。取 $a=h e^r,\ b=h e^{-r-\tau}$，就有
$$
 \begin{aligned}
     e^{\tau/2}h^{-2}I_h(\tau)
       =\int_{\mathbb R}\big\{&
       \langle T_{P_g}(a-h)\xi,\ V(\tau) T_{Q_g}(h-b)\xi\rangle\\
           &-\langle T_{P_g}(-a-h)\xi,\ V(\tau) T_{Q_g}(h+b)\xi\rangle
                                   \big\}\,dr .                     \tag{5}
 \end{aligned}
$$
确实两个上行系数的积来自
$(e^r-1)/(2\sinh(r/2))=e^{r/2}$ 和
$(1-e^{-r-\tau})/(2\sinh((r+\tau)/2))=e^{-(r+\tau)/2}$；
下行换成 $\cosh$ 后有相同的绝对系数和负号。$\mathcal J$ 在下行两槽同时消去。这里 $ds/s=2\pi\,d\alpha$，Fourier 配对另给 $2\pi$，所以没有额外的常数。

在 $r\ge0$，$dr=da/a$。对两项作下列替换，
$$
         h\pm b\ \mapsto\ h,\qquad
                         \pm a-h\ \mapsto\ \pm a .
$$
总误差至多 $C_\eta h^\eta N_{1+\eta}^2$。给出两类小参数的细节。对 $0<\eta<1$，由标量指数的积分余项及谱定理有
$$
 \begin{aligned}
 \|T_B(l)\xi\|&\le\|B\xi\|,\qquad
       \|(T_B(l)-B)\xi\|\le C_\eta |l|^\eta \|B^{1+\eta}\xi\|,\\
       \|T_B'(l)\xi\|&\le C_\eta |l|^{\eta-1}\|B^{1+\eta}\xi\|,
                                                     \quad l\ne0 .
 \end{aligned}                                                       \tag{6}
$$
末式微分商式，先扣线性项。前两种生成元的 $1+\eta$ 次幂在范数上分别由 $C^{1+\eta}$ 乘对应整光向能量的同次幂控制。对 $0\le r\le 2+|\tau|$，各参数均为 $O_\tau(h)$，直接用中项。其余部分在 $h$ 附近的损失至多 $C_\tau b h^{\eta-1}$ 倍，另两项至多 $C h a^{\eta-1}$ 倍。沿 $dr$ 积分即得。只用 $\operatorname{Dom}H$ 时同一证明以 $\eta=0$ 给 $O(N_1^2)$，这时末式可直接由 $2\|B\xi\|/|l|$ 得到。

余下第一槽出现
$$
   \int_h^\infty [T_{P_g}(a)-T_{P_g}(-a)]\xi\,\frac{da}{a}
      = 2 i\int_h^\infty(1-\cos(aP_g))\xi\,\frac{da}{a^2}
      = i\pi P_g\xi+O_\eta(h^\eta N_{1+\eta}) .
$$
用 $\int_0^\infty(1-\cos y)y^{-2}dy=\pi/2$，遗漏段由
$1-\cos y\le C |y|^{1+\eta}$ 支配。只需 $N_1$ 时同一积分范数由 $\pi\|P_g\xi\|$ 控制。第二槽的 $T_{Q_g}(h)$ 换成 $Q_g$ 用 (6)。故此半轴主项为 $-i\pi\langle P_g\xi,V(\tau)Q_g\xi\rangle$。

在 $r<0$ 用 $b$ 作变量，$b\ge h e^{-\tau}$。第一槽换成 $T_{P_g}(-h)$，第二槽的 $h\pm b$ 换成 $\pm b$。同一估计给相同误差；第二槽现在出现 $T_{Q_g}(-b)-T_{Q_g}(b)$，积分主项为 $-i\pi Q_g$。两半相加，得到 (4)、(2) 型余项及只需 $N_1$ 的一致上界。在 $H$ 的谱上截断 $\xi$，用极化和一致上界把 $o_\xi(h^2)$ 传到整个 $\operatorname{Dom}H$。这些论证在 $\tau$ 的任一紧集上一致。

## 在补域上对齐二次项

记 $j_f(\xi)=\operatorname{Im}\langle P\xi,Q\xi\rangle$。在[图投影平方差 (8)](graphlog.md#两个正交投影的共同部分)中取 $\tau=0$ 后积分，末项非负，结合 (3)–(4) 得
$$
       (K_h-K_0)[\xi]\ge 2\pi h L_f[\xi]
                          -4\pi h^2 j_f(\xi)-O_\eta(h^{2+\eta}N_{1+\eta}^2).
                                                                    \tag{7}
$$
常数处 $f=C$ 不需误差。对 $g_0=C-f$ 作同一估计，先由楔模共轭 $J$ 反射，后将整图平移至顶平面 $z=Ch$。如[反向比较](graphlog.md#在上方平面作反向比较)所示，向量换成 $J\xi_h$，其中
$$
       \xi_h=e^{-ih C D}\xi,\qquad
                    D=P_1^v-P_1^q .
$$
$J$ 反线性且保持各光向能量，故 $j_{g_0}(J\xi_h)=-j_{g_0}(\xi_h)$。由此
$$
 \begin{split}
     (K(M(Ch))-K_h)[\xi]\ \ge\,
         2\pi h L_{g_0}[\xi_h]
            +4\pi h^2 j_{g_0}(\xi_h)-O_\eta(h^{2+\eta}N_{1+\eta}^2).
 \end{split}                                                         \tag{8}
$$
因 $|D|\le H$，$\|\xi_h-\xi+ihCD\xi\|\le C_\eta h^{1+\eta}N_{1+\eta}$ 且
$\|H(\xi_h-\xi)\|\le C_\eta h^\eta N_{1+\eta}$。所以
$$
 \begin{aligned}
   L_{g_0}[\xi_h]&=L_{g_0}[\xi]
     +2h C\,\operatorname{Im}\langle L_{g_0}\xi,D\xi\rangle
                      +O_\eta(h^{1+\eta}N_{1+\eta}^2),\\
     j_{g_0}(\xi_h)&=j_{g_0}(\xi)+O_\eta(h^\eta N_{1+\eta}^2).
 \end{aligned}
$$
需要的相消是
$$
        j_{C-f}(\xi)+C\,\operatorname{Im}
                      \langle L_{C-f}\xi,D\xi\rangle=j_f(\xi).
$$
直接展开即可。$\langle P_1^v\xi,P_1^q\xi\rangle$ 及两份同向配对均为实数。于是 (8) 中的二次系数正是 $4\pi j_f$。用常数平面精确式 $K(M(Ch))-K_0=2\pi Ch H$ 得 (7) 的反向，(1)–(2) 对非负 $f$ 成立。

有号 $f$ 取 $k=f+C\ge0$，$M(hf)$ 由 $M(hk)$ 下移 $Ch$。向量改为 $e^{ihCD}\xi$，扣去常数平面的贡献。仍有
$j_k+C\operatorname{Im}\langle L_k\xi,D\xi\rangle=j_f$，这是上式中把 $C-k=-f$ 代入，且 $j_{-f}=j_f$。因此 (1) 保持。负 $h$ 同样以 $-f$ 处理。上述余项证明取 $\eta=0$ 给 $C h^2N_1^2$；共同域上的差先按 $H$ 形式上盖延拓，再由极化和在 $\operatorname{Dom}H$ 内截能及推进平均的稠密性得到全域 $o(h^2)$。这也说明有界 Lipschitz 族中的 $o_\xi(h^2)$ 对每个固定 $\xi$ 一致。

## 图投影余量

对 $0\le f\le C$，取 (3) 的 $g$，由等式 (1) 和 (4) 回代[投影的最后一项](graphlog.md#两个正交投影的共同部分)，有
$$
       \boxed{\quad
      \int_0^\infty\|(D_s-D_s^+-D_s^-)\zeta\|^2\,\frac{ds}{s}
                                       =o_\xi(h^2).
               \quad}                                               \tag{9}
$$
同一非负量有 (2) 及 $C h^2 N_1^2$ 两个上盖。只要 $\xi\in\operatorname{Dom}H$ 即可。确实在共同域上先作计算；按投影差的平方积分及常数平面上盖，三份向量各自在 $L^2(ds/s)$ 对 $H$ 形式范数连续。因而传至所称全域。这是整张 Tomita 图在两份光面增量上的强近似，尚未对单侧熵作形状微分。
