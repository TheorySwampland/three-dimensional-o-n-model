# 用一个转角的低能谱识别三维角流二点

**格点定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取[单层旋转的无条件能量律](jumps.md)中的任一非零实形状 $f$，置 $q=\int|\nabla f|^2$。写 $T=T_q$ 为极限格步能量，$F(x)=\Pr\{T\le x\}$，
$$
              b(l)=E e^{-lT}=\exp[-q v(l)],\qquad l\ge0 .
$$
只需用一个 $f$，不假设磁场极限或标准柱曲率。$K_{ij}(x)$ 为[真实净流协方差](../kelvin/flux.md)，位移按键心取，$A(r)$ 为 $K_{11}(n e_1)$ 的正转移插值。

## 两个倍率

对任意 $c\ge0$，以下条件等价。

1. $r^4 A(r)\to 2c/\pi$。
2. 所有分量及方向同时有
   $$
        K_{ij}(x)=\frac{2c}{\pi |x|^4}
                   (2 x_i x_j/|x|^2-\delta_{ij})+o(|x|^{-4}).
                                                                  \tag{1}
   $$
   固定阶格差分时余项每阶再省一幂。
3. $b(2n)/b(n)\to2^{-qc}$ 且 $b(3n)/b(n)\to3^{-qc}$，$n$ 仅取正整数。
4. 对每个 $t>0$ 有 $F(tx)/F(x)\to t^{qc}$，$x\downarrow0$。

成立时 $c>0$。即使第三项只假定两个比值各自收敛到正数，也必有这样的 $c$。这里两倍率针对每个整数 $n$，没有只在二进子列上测试。由[小幂距离的相对误差](jumps.md#薄带计算)，第三项可直接改成真实格点配对之比
$$
  \frac{\langle\psi_R,U_R(f) A_{\rm tr}^{kn} U_R(f)^*\psi_R\rangle}
       {\langle\psi_R,U_R(f) A_{\rm tr}^{n} U_R(f)^*\psi_R\rangle},
              \qquad k=2,3,
$$
其中 $A_{\rm tr}$ 是正转移，$\psi_R$ 任取 $-\log A_{\rm tr}\le u/R$ 的单位态，$R=R(n)$ 只须 $3n\le R^\alpha$。因此所读的是一份只用一次旋转的能量分布在相邻时间量级的读数。

## 从能量律到径向核

令 $\sigma$ 是[横向整层正测度](../kelvin/flux.md#从一列横向整层配对出发)。它等于[旋转能量律](levy.md#能量律)中 $\nu$ 按 $m=-\log s$ 的像，因 $n\ge1$ 的矩已唯一确定 $(0,1]$ 上的测度。故
$$
      v'(r)=\int e^{-rm}\frac m4\coth^2(m/2)\,d\sigma(m)
          =\int e^{-rm}\frac{d\sigma(m)}{m}+O(r^{-2-\eta}).
$$
确实在 $m\le1$ 两个权相差 $O(m)$，用
$\int e^{-rm}d\sigma(m)=O(r^{-1-\eta})$；高质量尾指数衰减。任意固定次微分也如此，误差每阶再省一幂。故[正质量表示 (1)](../kelvin/flux.md#两种表示)中
$$
         P(x)=\frac{v'(|x|)}{2\pi |x|}+O(|x|^{-3-\eta}).
$$
特别某个 $\delta>0$ 使
$$
  \boxed{\qquad
           \pi r^4 A(r)=r v'(r)-r^2 v''(r)+O(r^{-\delta}).
        \qquad}                                                     \tag{2}
$$
这里亦可直接用该文的径向恢复式，误差保留任意固定阶导数。

## 幂次与收敛

先有量级等价
$$
 \boxed{\quad
    \sup_{n\ge1}\frac{b(n)}{b(2n)}<\infty
       \quad\Longleftrightarrow\quad
        A(r)=O(r^{-4})
       \quad\Longleftrightarrow\quad
        K_{ij}(x)=O((1+|x|)^{-4}).
       \quad}                                                       \tag{3}
$$
事实上第一项等价于 $r v'(r)$ 有界，由正谱使 $v'$ 非负非增。任意 $k\ge1$ 都有
$$
                  |v^{(k)}(r)|\le C_k r^{1-k}v'(r/2).
$$
故 (2) 给出轴向四次界。反向用 $-v''\ge0$。其余方向由[径向张量](../kelvin/transverse.md#结论)及 $A$ 的正谱导数界立即得到。

若第三个倍率条件成立，先有 (3)。因为 $v'$ 递减且 $O(1/r)$，用整数测试的两个极限也适用于实半径。由上述导数估计，$v(Rt)-v(R)$ 沿任意 $R\to\infty$ 可抽出 $C^\infty_{\rm loc}(0,\infty)$ 极限 $g(t)$。它满足
$$
             g(1)=0,\qquad g(2t)-g(t)=a,\qquad
                                 g(3t)-g(t)=b_0
$$
其中 $a,b_0$ 由两极限决定。$t g'(t)$ 在 $\log t$ 坐标上有两个无理比的周期，故为常数 $c$，从而 $a=c\log2,\ b_0=c\log3$。全体子列都给 $g=c\log t$。用 (2) 及导数得到第一项及 (1)。

反之第一项给第三项，因为 (2) 给
$$
              -(v'(r)/r)'=(2c+o(1))/r^3 .
$$
由 $v'(r)/r\to0$ 积分得 $r v'(r)\to c$。整数轴值极限也足以给第一项，因 $A$ 正且非增，故 (1) 反推第一项。这些条件还给出 $v(r)/\log r\to c$，所以 $c=0$ 被[对数下界 (2)](jumps.md#无条件的时间范围)排除。

## 谱端点的等价

写 $d=qc$。若 $b(tL)/b(L)\to t^{-d}$ 对所有 $t>0$ 成立，在 $T$ 的律中以 $e^{-LT}/b(L)$ 改权。此时 $LT$ 的 Laplace 变换趋于 $(1+t)^{-d}$，即形状参数 $d$、率一的 Gamma 律，$d=0$ 用零点质量。可先取 $e^{-LT}$ 的整数矩证明弱收敛。故每个 $t>0$，
$$
                F(t/L)/b(L)\longrightarrow
                               t^d/\Gamma(1+d)
$$
由在 $[0,t]$ 乘回指数得到。这给第四项。前段已经证明第三项给所有正实倍率。

反向先说明 $F(x)>0$ 于每个 $x>0$。这由正跳表示，先截去全部大于小阈值的跳，余下总量均值可做任意小。若第四项成立，分部积分得
$$
        b(L)/F(1/L)=
            \int_0^\infty e^{-u} \frac{F(u/L)}{F(1/L)}\,du
                      \longrightarrow\Gamma(1+d).
$$
在足够小 $x$ 上 $F(2x)\le C F(x)$，沿二幂迭代并在较大 $x$ 用 $F\le1$，比值由固定多项式上盖，故可取极限。于是第四项给第三项。

## 同缝的欧氏圆盘

这里用欧氏圆盘而非格方形，令
$$
     m(r)=\tfrac14\sum_{0<|z|\le r}|z|^2[-K_{00}(0,z)] ,
                       \qquad z\in\mathbb Z^2 .
$$
无须 (3)，有常数 $C_0$ 和 $\delta'>0$ 使
$$
   \boxed{\quad
          m(r)=v(r)-\tfrac34 r v'(r)+\tfrac14 r^2 v''(r)
                            + C_0 + O(r^{-\delta'}).
        \quad}                                                     \tag{4}
$$
确实[旋转主项](../kelvin/transverse.md#结论)在该平面为 $A(t)+tA'(t)/2$。乘 $|z|^2$ 后余核按二维格点绝对求和，尾为 $O(r^{-\delta})$。将主项换成半径一至 $r$ 的圆环积分，误差也是常数加 $O(r^{-\eta})$，由键心胞内一阶导数界 $O(t^{-2-\eta})$ 及外周 $O(r)$ 只格胞的误差 $O(r^{-1-\eta})$。积分的径向导数为
$$
    -\tfrac\pi2 r^3(A(r)+r A'(r)/2)
      =\tfrac14(v'(r)-r v''(r)+r^2 v'''(r))+O(r^{-1-\delta}).
$$
用 (2) 的导数版并积回即得 (4)。这里的幂余项不要求先有四次衰减，也不把 $v$ 本身替换成一个常系数对数。
