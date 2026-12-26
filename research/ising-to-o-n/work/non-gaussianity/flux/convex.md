# 正则输运的对称导数与角误差

**研究推导，待复核。** 取[收缩流](ode.md)的固定有限盒、实转动 $J$、实际报告 $Y=X+\xi$ 和条件密度 $p$，记 $n$ 为实坐标数，$n\asymp A=L^2$。这里直接换一份将 $Y$ 与标准高斯 $Z$ 配对的联合律。整个构造对固定外界逐份使用。记
$$
             s_p(y)=-Jy\cdot\nabla\log p(y).
$$
有 $\mathbb E s_p^2\lesssim L\log(2L)$，由[两层旋转](ode.md#反向输运)。以下只用这个角度界、位移 $|X|\le CL$ 和标准正态卷积。

## 耦合与结论

任取 $\lambda\ge1$，在边缘为 $p,\gamma$ 的耦合中最小化
$$
          D(\pi\Vert p\otimes\gamma)-\lambda\mathbb E_\pi[Y\cdot Z].
$$
$\gamma$ 表标准高斯。取所得耦合，用
$$
     S(y)=\mathbb E[Z\mid Y=y],\quad T(z)=\mathbb E[Y\mid Z=z],\quad
     A_y=D S(y),\quad B_z=D T(z)
$$
记两份回归及其导数。$A_y$ 用下标与面积 $A$ 区别。两份回归均为凸梯度，光滑，且
$$
  \boxed{\qquad
      0\prec A_y\preceq I,\qquad
      B_z\succeq \frac1{1+\lambda^{-1}}I,\qquad
      \mathbb E\operatorname{Tr} B_Z\lesssim A .
        \qquad}                                                      \tag{1}
$$

两向均可用相应逆导数计价。置
$$
     U(y)=A_y Jy-JS(y),\qquad W(z)=B_z Jz-JT(z).
$$
则
$$
 \boxed{\quad
    \mathbb E\left[
           U(Y)^{\mathsf T}A_Y^{-1}U(Y)
                   +W(Z)^{\mathsf T}B_Z^{-1}W(Z)\right]
           \lesssim L^{3/2}\sqrt{\log(2L)} .
      \quad}                                                        \tag{2}
$$
相对[逆向常范数界](ode.md#反向输运)，这里付出的幂较大，但导数对称且包含正向回归的加权误差。没有把回归当成精确互逆映射。

## 正密度与导数界

写出有限维细节。最小值存在，因边缘固定而紧，交叉内积在截断后连续，二次矩尾一致可控，熵下半连续。乘积律有有限值，严格凸性给唯一性。最优密度相对乘积几乎处处为正，否则向乘积律混合时，在零集上熵的右导数为负无穷，其余处的增加由凸性给出有限上界。最优密度有形式
$$
        \frac{d\pi}{d(p\otimes\gamma)}
               =\exp(\lambda y\cdot z-f(y)-g(z)).
$$
确实选 $y,y'$ 与 $z,z'$ 四处作矩形变分，在两条对角各加等量、另两处同量扣去。具体将四元组的有界测试乘以乘积参考 $p(dy)p(dy')\gamma(dz)\gamma(dz')$，分别按四个角投影后作上述有号和；先限于四处密度均在 $[1/M,M]$ 且四点有界的组。变分保边缘并可双向使用。故对数密度减 $\lambda y\cdot z$ 后的四点差几乎处处为零。送截断趋于无穷再用 Fubini，即得所列分解。

由边缘约束，
$$
       e^{f(y)}=\int e^{\lambda y\cdot z-g(z)}d\gamma(z),\qquad
       e^{g(z)}=\int e^{\lambda y\cdot z-f(y)}p(dy).
$$
各自有限的集合凸且满测，故处处有限，取此版本便均为光滑凸函数。于是
$$
    \nabla f=\lambda S,\quad \nabla g=\lambda T,\quad
    A_y=\lambda\operatorname{Cov}(Z\mid y),\quad
    B_z=\lambda\operatorname{Cov}(Y\mid z) .
$$

用两条基本的协方差比较。对光滑正密度 $e^{-V}$，若 $\nabla^2 V\succeq cI$，则协方差至多 $c^{-1}I$。可直接对 $\mathcal L=\Delta-\nabla V\cdot\nabla$ 分部，
$$
     \int(\mathcal L h)^2e^{-V}
       =\int(\|\nabla^2h\|_{\rm HS}^2+
                      \nabla h\cdot\nabla^2 V\nabla h)e^{-V}.
$$
对紧支光滑 $h$ 用此式，故线性函数与 $\mathcal L h$ 的配对以其梯度模乘 $\|\mathcal L h\|_2/\sqrt c$ 为界。$\mathcal L h$ 的像在均值零空间稠密，因为正交者弱解 $\mathcal L w=0$，局部椭圆正则性给光滑性，再用截断平方乘 $w$ 测试有
$\int\chi^2|\nabla w|^2e^{-V}\le4\int w^2|\nabla\chi|^2e^{-V}$，取扩张截断即知是常数。反向若 $\nabla^2 V\preceq C I$，并有高斯尾及导数至多线性增长，则协方差至少为 $C^{-1}I$，由坐标与相应得分的配对为一、得分的平方均值为相应二阶导数均值得到。

先对给定 $Y$ 的 $Z$ 用前一条，有 $a=\sup_y\|A_y\|_{\rm op}\le\lambda$。又 $-\nabla^2\log p\preceq I$ 来自正态混合。给定 $Z$ 后 $Y$ 的负对数 Hessian 至多 $(1+\lambda a) I$，且为标准高斯混合乘凸势的负指数及线性指数，有高斯尾；一阶导数至多线性增长。故 $B_z\succeq (a+\lambda^{-1})^{-1}I$。再对 $Z$ 的条件律使用第一条，
$$
        a\le\frac1{\lambda^{-1}+(a+\lambda^{-1})^{-1}},
                     \qquad a(a+\lambda^{-1})\le1 .
$$
这给 (1) 前两项。按高斯分部 $\mathbb E\operatorname{Tr} B_Z=\mathbb E[Z\cdot T(Z)]\lesssim A$，用径向截断递增和 $B_z$ 半正定即得，无需事先假设导数可积。

## 角度的两个投影

记
$$
       H(y)=Jy\cdot S(y),\qquad K(z)=Jz\cdot T(z).
$$
直接转动两个变量，联合得分为 $s_p+\lambda H+\lambda K$。它给定 $Y,Z$ 中任一个变量的条件期望分别是相应边缘得分，故
$$
       H=-\mathbb E[K\mid Y],\qquad
       K=-\mathbb E[H+\lambda^{-1}s_p\mid Z].
$$
两式相乘配对，
$$
       \mathbb E K^2-\mathbb E H^2=\lambda^{-1}\mathbb E[H s_p].
                                                                    \tag{3}
$$
还有
$$
       \mathbb E K^2\le\mathbb E|JT(Z)|^2\lesssim A.                \tag{4}
$$
这一步节省一个面积因子。对紧支光滑向量场 $V$ 用两次高斯分部，
$$
       \mathbb E(Z\cdot V-\operatorname{div}V)^2=
                 \mathbb E |V|^2+\mathbb E\operatorname{Tr}[(DV)^2].
$$
取 $V=JT$，散度为零，$\operatorname{Tr}[(J B_z)^2]=-\|B_z^{1/2}J B_z^{1/2}\|_{\rm HS}^2\le0$。可以先作截断，因 $\|B_z\|_{\rm HS}\le\lambda\mathbb E[|Y|^2\mid Z=z]$，固定 $L,\lambda$ 时所有所需矩有限。

最后 $U=\nabla H,\ W=\nabla K$。对两个投影式微分，
$$
    U=-\lambda\operatorname{Cov}(Z,K\mid Y),\qquad
    W=-\lambda\operatorname{Cov}(Y,H+\lambda^{-1}s_p\mid Z).
$$
条件线性回归和 (3) 给
$$
 \begin{aligned}
   \mathbb E\, U^{\mathsf T} A_Y^{-1}U
       &\le \lambda\mathbb E\operatorname{Var}(K\mid Y)
        =\mathbb E[H s_p],\\
   \mathbb E\, W^{\mathsf T} B_Z^{-1}W
       &\le\lambda\mathbb E\operatorname{Var}(H+\lambda^{-1}s_p\mid Z)
        =\mathbb E[H s_p]+\lambda^{-1}\mathbb E s_p^2 .
 \end{aligned}
$$
由 (4) 和角得分界即得 (2)。

## 仍需控制的方向

由 (1)，$B_Z$ 中大于 $M$ 的本征值个数期望至多 $C A/M$。在其余方向，$W$ 的普通平方均值至多 $C M L^{3/2}\sqrt{\log(2L)}$，可取 $M=L^a$，$0<a<1/2$。而且
$$
      \mathbb E|Y-T(Z)|^2+\mathbb E|Z-S(Y)|^2
                      \lesssim A/\lambda .
$$
这是两份条件协方差的迹。因而若 $P_M$ 为 $B_Z$ 中大于 $M$ 的谱投影，则
$$
 \sup_{F\in C_c^\infty}
   \frac{|\mathbb E_p[JY\cdot\nabla F]|^2}{\mathbb E_p|\nabla F|^2}
   \ \lesssim\
      M L^{3/2}\sqrt{\log(2L)}
            +\liminf_{\lambda\to\infty}\mathbb E|P_M W|^2 .          \tag{5}
$$
确实对固定测试，$\mathbb E[JT\cdot\nabla F(T)]\to\mathbb E[JY\cdot\nabla F(Y)]$，而按高斯旋转不变性
$\mathbb E[B_Z JZ\cdot\nabla F(T)]=0$，故可先用 Cauchy 再取下极限，最后对测试取上确界。这里 $\lambda$ 的极限在固定盒上取。没有用本征值个数来替代 (5) 末项的平方权，也未对导数矩阵作无正则参数的极限断言。
