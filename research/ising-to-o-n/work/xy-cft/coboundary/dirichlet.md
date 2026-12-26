# 零向平移的实投影差给出截锥能量

**研究推导，待复核。** 用[复返样本上的共同谱](bessel.md#共同谱)，不要求二点纯幂。取真实内部截锥 $F=F_1$、楔形 $W$，写 $T(a)=e^{iaP_v}$。将 $G=p_W-p_F$ 视为实正交投影。对任意一次复向量 $\eta$，有
$$
 \boxed{\quad
 Q[\eta]=\frac1\pi\int_{\mathbb R}\!\int_0^\infty
          \|G(T(a+h)-T(a))\eta\|^2\frac{dh\,da}{h^2}.
 \quad}                                                              \tag{1}
$$
这里 $Q$ 是[半侧模平移](order.md#半侧模平移)生成元，可取无穷形式值。特别地，[正时间点的有号平均](signed.md#一枚读数)只需同一图参数一的实投影差，不必计算小参数图预解式。

## 积分先做共同平移

由[实投影的半轴计算](real.md)及其[一般二点版本](bessel.md#支撑结论)，若 $f=\mathscr R\eta$，则
$$
      \|GT(a)\eta\|^2
          =\int dy\int_{s>0}
               \langle f(s+a,y),[1-M([0,s-y^2])] f(s+a,y)\rangle ds .
$$
负上端的谱窗取零。非负换序，先对 $a$ 积分再对 $s$ 积分，得到
$$
          \int_{\mathbb R}\|GT(a)\eta\|^2da
            =\int dy\,ds\left(
                       y^2\|f(s,y)\|^2+Z[f(s,y)]\right),
$$
$Z[\cdot]$ 用[质量压缩形式](outer.md#质量导数的上盖)。实半轴变换对 $p$ 等距；$M$ 在质量方向保持实值。因而将 $k$ Fourier 到 $y$ 的向量记为 $\eta^\vee(p,y)$ 时，右侧也等于
$$
              \int\frac{dp}p\,dy
                     \big(y^2\|\eta^\vee(p,y)\|^2+Z[\eta^\vee(p,y)]\big).
$$
可先按每个有界实算子 $1-M([0,r])$ 的平方根用等距，再积分。以 $(T(h)-1)\eta$ 代入后，按 $dh/(\pi h^2)$ 积分使右端多一个因子
$$
                    \int_0^\infty |e^{iph}-1|^2
                                         \frac{dh}{\pi h^2}=p .
$$
因此结果为 $P_v(Y^2+Z)$ 的期望，证得 (1)。

## 有限项单调增大

另取任意 $\lambda>0$，以通常 Laguerre 多项式 $L_n$ 和 $L_{-1}=0$ 定义
$$
    \eta_n=e^{-\lambda P_v}
                   \big[L_n(2\lambda P_v)-L_{n-1}(2\lambda P_v)\big]\eta .
$$
有正项级数
$$
           Q[\eta]=\pi\sum_{n\ge1} n
                       \big(\|G\eta_n\|^2+\|G(i\eta_n)\|^2\big).       \tag{2}
$$
确实，先把 (1) 对称化成系数 $1/(2\pi)$ 的全实轴双积分。在上半平面用
$$
              a=i\lambda\frac{1+w}{1-w},\qquad |w|<1 .
$$
边界双积分的核 $da\,db/(a-b)^2$ 变成 $d\theta\,d\varphi/|e^{i\theta}-e^{i\varphi}|^2$，$w=e^{i\theta}$。向量函数 $T(a)\eta$ 在盘中有界全纯，Taylor 系数恰为 $\eta_n$，可先在 $p$ 有界谱上展开再用边界有界收敛。因此作用 $G$ 后的实三角级数在第 $n>0$ 档的余弦和正弦系数为 $G\eta_n,G(i\eta_n)$。先固定角差积分公共转角，由 Parseval 和非负换序，第 $n$ 档得到因子 $\pi n$，即 (2)。

两式也允许将 $p_F,Q$ 一起换为[抛物线外楔交](../action/moment.md)的实投影和正生成元。所用半侧关系及光面平移、零向旋转协变仍然成立。其值至多为内部截锥对应量，因为 $G$ 的像变小。因而若能对外楔交的 (1) 或 (2) 给出[有号平均 (2)](signed.md#一枚读数)所需的反向下界，内部读数亦足以给共形。这里尚未从有限项的非负性得出该下界。
