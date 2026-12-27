# 标量 Casimir 预解式的平面热步分解

**研究推导，待复核。** 取伸缩不动的三维临界自由 XY 磁聚点及一枚非平凡物理荷，最低径向能量为三。用[保球测度](weight.md#积分与保测变换)的 $\rho,u,u_z$ 和[不变事件及标量 Casimir](../pulse/casimir.md#概率算子)的 $\sigma,\mathcal I,\mathcal C,\Pi_1$。以下全在除以 $W$ 后的 $\rho$ 图中读取算子，$S_t=e^{-tH}$ 为平面正热步。**不需要**有非零的热调和余量。

## 结论

用半空间坐标 $(x,y)\in\mathbb R^2\times(0,\infty)$，$y$ 是距面的深度，球心为 $(0,1)$，对应[半空间到球的实映射](../pulse/orthant.md#半空间映到球内)。记 $\mathcal A$ 为只要求水平平移和正伸缩不变的事件域，$\mathcal I\subset\mathcal A$ 还要求对整个保球群 $\mathsf G$ 不变。下节给出物理角记录的等变内点 $(X,Y)$ 和 $\mathcal A$ 上的概率 $\sigma_{\mathcal A}$，它延拓 $\sigma$。

若 $f$ 为有界 $\mathcal I$ 可测函数，$0<\Re p<2$，置
$$
                V_p f=Y^{-p}\int_0^\infty t^{p-1} S_t f\,dt .
$$
该式绝对收敛且给出 $\mathcal A$ 可测函数。用 $\mathrm B$ 表欧拉 Beta 函数。对任意两份这样的测试有**双线性**等式
$$
    \boxed{\qquad
      \int V_p f\,V_{2-p}g\,d\sigma_{\mathcal A}
           =\frac{\mathrm B(p,2-p)}2
                        \int f\,\Pi_1 g\,d\sigma .
            \qquad}                                                \tag{1}
$$
特别 $V_1$ 是一个保正的因子。对于每个实数 $\omega$，$V_{1+i\omega}$ 延拓成二阶有界算子，且
$$
      V_{1+i\omega}^*V_{1+i\omega}
         =\frac{\pi\omega}{\sinh(\pi\omega)} (2+\mathcal C)^{-1},
                                                                    \tag{2}
$$
零频因子按一读取。证明用到同一份物理荷上平面热步和球内热步的关系，不能只靠一族抽象紧概率算子的谱。

## 固定一片水平面积

按[球面读数的双曲重心](../pulserow/escape.md#从一份角记录抽一个点)取等变内点 $(X,Y)$，使用[保球权的概率密度](weight.md#任意子球及推进)。这里 $U_g$ 是在 $\rho$ 图上保测的复合作用，约定 $U_g F(X,Y)=F(g^{-1}(X,Y))$。先对所有非负函数取积分。写
$$
  \kappa=4\pi/3,\quad c_*=\frac1{8\kappa},\qquad
  d\gamma(x,y)=c_*\,d^2x\,dy/y^3 .
$$
$g0$ 对保球 Haar 的像就是 $\gamma$，这由[整群积分的归一 (3)](../pulse/orbit.md#在不变事件上计算密度)换元得到。该处有 $Tu=\int_{\mathsf G} U_g u\,dg=1$，故对不变非负 $b$，
$$
              \int F(X,Y)b\,d\rho
                  =\int F\,d\gamma\int b\,d\sigma .
$$
确实在左侧插入 $Tu$，将作用移到 $F$，用任一双曲内点的 Haar 像都是 $\gamma$。对 $b$ 仅 $\mathcal A$ 可测时，仍有
$$
              \int F(X,Y)b\,d\rho
                  =\int F\,d\gamma\int b\,d\sigma_{\mathcal A} .
$$
对于指标 $b$，左侧给至多 $\gamma$ 的平移及伸缩不变测度，故是 $\gamma$ 乘一个常数。用一份正的有限体积窗读取此常数便定义了概率 $\sigma_{\mathcal A}$，单调逼近即得后式。

另对水平平移不变的 $b$ 写
$$
                 \mathcal L(b)=\int_{\{X\in[0,1)^2\}} b\,d\rho .
$$
平面热步保持这类函数，在这个积分下仍然自伴。确实对 $b,c\ge0$，给 $\mathcal L(bS_t c)$ 的内变量再按 $X\in j+[0,1)^2$ 分割，$j\in\mathbb Z^2$。逐项用 $\rho$ 上的自伴性和同时平移 $-j$，再求和就得 $\mathcal L(c S_t b)$。这允许无穷值，各步先用非负截断即可。

## 单步压缩

先证
$$
               \mathcal L(f S_t g)=
                      \frac{c_*}{2t^2}\int f\,\Pi_1 g\,d\sigma
                               \qquad(t>0) .                        \tag{3}
$$
取标量初级 $\eta$，能量 $3+\beta$，$\beta\ge0$，记 $k0=(x_k,y_k)$。有
$$
               S_t(T\eta)=
                   \int_{\{y_k>t\}}(1-t/y_k)^\beta U_k\eta\,dk .   \tag{4}
$$
为说明相切边界上该式仍成立，先取 $0<s<1$，令
$b=t(1+s)/(1-s)$，$L_b$ 表物理长度乘 $b$，$R_s=L_b s^D L_{1/b}$。由[全群平均的压缩计算](../pulse/casimir.md#计算一次压缩)和[同心球的变量替换 (3)](clock.md#热步和保球群的局部平均)，
$$
       R_s(T\eta)=\int_{r_s(k)>0} r_s(k)^\beta U_k\eta\,dk ,
       \quad
       r_s(k)=\frac1s\left(
                1-\frac{(1-s^2)(|x_k|^2+(y_k+b)^2)}
                                {4b y_k}\right) .
$$
具体地，置 $z$ 为 $(x_k/b,y_k/b)$ 的球坐标。上式积分域为 $|z|<s$，$r_s=s(1-|z|^2/s^2)/(1-|z|^2)$。同心球替换在 $r^3\,dg$ 中的 $s^3$ 正好消去 (3) 所用的 $s^{-3}$。这里只用该页的群几何，不用调和输入。右端由 $T|\eta|$ 支配，按[有限带的群平均 (4)](../pulse/casimir.md#有限带向量的群平均)它在 $\sigma$ 下二阶，因此在 $u\,d\rho$ 下一阶。$s\uparrow1$ 时 $r_s(k)\to1-t/y_k$，得到所需右端的一阶收敛。

核对左端。令 $a=-\log s$。用[三项正热分解 (4)](dominate.md#保留径向热时间)，
$$
          R_s=S_{b\tanh(a/4)}\,e^{-b^{-1}\sinh(a/2) C}
                                          S_{b\tanh(a/4)} .
$$
这里 $C$ 是反演后的时间能量。$b\tanh(a/4)\to t/2$，所以 $R_s\to S_t$ 于物理二阶空间的强拓扑。且
$$
     \int u R_s F\,d\rho\to\int u S_t F\,d\rho
                       \qquad(0\le F\in L^1(\sigma)).
$$
事实上 $R_s u$ 和 $S_t u$ 都是某个 $U_g u$ 乘标量。对 $S_t$ 由 $S_t u=(1+t)^{-3}L_{1+t}u$，对 $R_s$ 由[保球群作用 (2)](weight.md#积分与保测变换)和 $s^Du_z=s^3u_{sz}$。这些标量恰为各自的二阶范数，按强收敛相趋，而 $\int F U_g u\,d\rho=\int F\,d\sigma$。因此对 $F$ 取递增的 $\rho$ 二阶有限截幅，两端的截幅误差在 $u\,d\rho$ 下一阶趋零，对 $R_s$ 的误差先取 $s\uparrow1$ 上极限再撤截幅。故 $R_sF\to S_t F$ 于这一阶空间。对 $T\eta$ 分解即证 (4)。

在 (4) 右端取 $k=N_x L_y R$，$N_x$ 为水平平移，$R$ 为球心旋转，Haar 为 $d\gamma(x,y)dR$。给定 $y,R$，有
$$
 \begin{aligned}
       \int_{\mathbb R^2}\left(\int_{\{X\in[0,1)^2\}}
                   f U_{N_x L_y R}\eta\,d\rho\right)d^2x
              &=\int f \eta\,d\rho=\int f(T\eta)\,d\sigma .
 \end{aligned}
$$
确实先将 $N_x$ 移到水平窗，其对 $x$ 的积分为一，再用 $f$ 不变。绝对收敛由同式用 $|f|,|\eta|$ 得到。最后
$$
            \int_t^\infty(1-t/y)^\beta\frac{dy}{y^3}
                               =\frac{t^{-2}}{(\beta+1)(\beta+2)} .
$$
所以 (3) 对 $g=T\eta$ 成立，由[预解式的谱 (1)](../pulse/casimir.md#概率算子)即知。取 $\eta=u$ 得 $g=1$ 的边缘公式，反向亦有相同公式。对有限分割用 Cauchy 即得左边双线性型在二阶上的范数至多 $c_* /(2t^2)$，且为有界函数和二阶函数的连续配对。由 $T\eta$ 的完备性，(3) 对所有二阶测试成立。

## 两步之间保留深度

对 $f,g\ge0$ 先取 $0<p<2$ 实数。伸缩关系 $L_a S_t f=S_{at} f$ 及 $L_a Y=Y/a$ 表明 $V_p f$ 对平移和伸缩不变。用 $1<Y<e$ 这一片计算
$$
 \begin{aligned}
      c_* \int V_p f\, V_{2-p}g\,d\sigma_{\mathcal A}
      &=\int_0^\infty\int_0^\infty
               t^{p-1}s^{1-p}
           \mathcal L\left(\mathbf1_{\{1<Y<e\}} S_t f\,S_s g\right)
                                                        \,dt\,ds\\
      &=\int_0^1 r^{p-1}(1-r)^{1-p}
           \mathcal L\left(S_r f\, S_{1-r}g\right)\,dr .
 \end{aligned}
$$
具体地，第二行令 $t=ar,\ s=a(1-r)$，雅可比为 $a$。$S_t f S_s g=L_a(S_r f S_{1-r}g)$，移去伸缩时，单位水平窗变成边长 $1/a$ 的水平窗，平移不变给出 $a^{-2}$。深度窗改为 $1<aY<e$，在 $da/a$ 下积分恰为一。再用 $\mathcal L$ 下的自伴性、半群律和 (3) 就得 (1)。

在 $f=g=1$ 时，由 (4) 取 $\eta=u$ 得 $S_t1$ 严格正，且上述乘积可积，故两个正因子各自有限，所有有界测试的绝对积分也有限。再取 $0<\Re p<2$，按同一证明用实部作绝对支配可得复数版本。$p=1+i\omega$ 时令 $f=\bar g$，用
$\mathrm B(1+i\omega,1-i\omega)=\pi\omega/\sinh(\pi\omega)$，由 $\Pi_1=2(2+\mathcal C)^{-1}$ 得 (2)。

此分解可用在任何只读不变事件的测试上。特别 $\sqrt2 V_1$ 把一次预解式写成保正因子与其伴随的乘积。因子仍把函数送到较大的事件域，因而本页没有推出求逆所得的二次型在截幅下减小，也未证明[更小参数的预解式保正](frequency.md#两种一阶排除检验)。
