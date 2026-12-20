# 两窗横向响应的二阶 Stieltjes 表示

## 定理

取整数 $N\ge2$、有限零场铁磁单位球面图，$u,v$ 为两组任意非负实窗。令 $H=u+v,\ W=u-v$。记 $X,Y$ 为正交的两个分量，$X_h,Y_h$ 为相应的窗口读数。用下标 $t$ 表示加入同向场 $tX_H$ 后取期望或协方差。置
$$
      q=\mathbb E X_u X_v,\quad D=-\kappa_4(X_H),\qquad
      K(t^2)=\mathbb E_t Y_u Y_v,\quad
      L(t)=\operatorname{Cov}_t(X_u,X_v).
$$
另记
$$
     F_t(c)=\mathbb E \exp(t(X_u+c X_v+\sqrt{1-c^2}\,Y_v)),
        \qquad -1\le c\le1,\qquad T(t)=t^2 K(t^2).
$$
$T(t)$ 是有限场相对转角曲率。两窗可重叠。

**结论。** 存在非负测度 $\mu$ 支撑在 $[0,\sqrt{D/6}]$ 上，满足
$$
 \boxed{\quad
         K(z)=\int\frac{d\mu(a)}{(1+az)^2},\qquad
         \int d\mu=q,\qquad \int a\,d\mu(a)\le D/12 .
       \quad}                                                        \tag{1}
$$
因此 $K$ 关于平方场强完全单调。$L(t)$ 则是实轴上的正定函数，特别地 $|L(t)|\le q$，且 $(-1)^k L^{(2k)}(0)\ge0$ 对每个 $k$ 成立。这里沿同一条射线改变两组源的共同倍数。

若 $q>0$，对所有 $z\ge0$ 及 $-1\le c\le1$ 有
$$
 \boxed{\quad
    \log\frac{F_{\sqrt z}(1)}{F_{\sqrt z}(c)}
        \ge (1-c)T(\sqrt z)
        \ge\frac{(1-c)z q}{(1+z D/(12q))^2}.
        \quad}                                                       \tag{2}
$$
特别地，取 $z_*=12q/D$ 即得
$$
                D\, T(\sqrt{z_*})\ge 3 q^2 .
$$
与[小角比较](../../longitudinal-zero/angle.md#结论)相比，(2) 可以直接在正交、反向等任意相对角使用，且下界在任意正场强为正。本页没有把有限场改成固定边界。

## 横向响应的矩阵式

先设 $H_i>0$。用[三元矩阵束](pencil-cumulant.md#三元矩阵束)，时间方向取 $H$，另一方向为空间轴上的 $W$。每个逼近物在齐次变量取一并归一化后为
$$
              \frac{\det(C+x I+y B)}{\det C}
                     \longrightarrow \mathbb E e^{-\mathrm i x X_H+yY_W}.
$$
矩阵 $B,C$ 实对称，$\|B\|_{\rm op}\le1$，$C$ 可逆。正交变换使 $C$ 对角，置 $c_i=C_{ii},\ d_i=1/c_i$。下标 $i$ 在矩阵式中标记矩阵坐标。以下各迹公式在有限维计算后取极限。因配分在真实场下严格正，复紧收敛保证各阶局部导数的收敛。

在 $x=\mathrm i t,y=0$，对 $y$ 求二阶对数导数并取实部，得
$$
     \mathbb E_t Y_W^2=\lim
            \sum_{i,j}B_{ij}^2
                \frac{t^2-c_i c_j}{(c_i^2+t^2)(c_j^2+t^2)} .
$$
另一方面，沿 $t$ 求一次对数导数再除以 $t$，用整体旋转给出的 Ward 等式，
$$
     \mathbb E_t Y_H^2=\frac{\mathbb E_t X_H}{t}
                     =\lim\sum_i\frac1{c_i^2+t^2}.
$$
在 $t=0$ 取连续值。相减后，$4K(t^2)=\mathbb E_t Y_H^2-\mathbb E_t Y_W^2$ 是以下表达式的极限，
$$
   \sum_i\frac{[I-B^2]_{ii}}{c_i^2+t^2}
       +\frac12\sum_{i,j} B_{ij}^2
                  \frac{(c_i+c_j)^2}{(c_i^2+t^2)(c_j^2+t^2)}.          \tag{3}
$$
每一项非负。若 $u,v$ 的支撑不交，则 $B^2=I$。因为此时最高齐次部分的两个变量代入给每个点的 Lorentz 二次型为 $(x^2-y^2)H_i^2$，故 $B$ 的全部本征值为一或负一。

## 谱测度及其一阶矩

每个 $(1+az)^{-1}(1+bz)^{-1}$ 都可写成
$$
             \int_0^1 [1+z(sa+(1-s)b)]^{-2}\,ds.
$$
故 (3) 除以四即给出 (1) 所需的正测度近似，允许其中一个参数为零。各测度的支撑上端不超过
$\max d_i^2\le(\operatorname{Tr} C^{-4})^{1/2}$。由[累积量计算](pencil-cumulant.md#累积量)，$\operatorname{Tr} C^{-4}\to D/6$。总质量由 (3) 在零处的值收敛，故可取弱极限。

将 (3) 对 $z=t^2$ 求导，在零处取负号，得到
$$
   \sum_i [I-B^2]_{ii}d_i^4
       +\tfrac12\sum_{i,j} B_{ij}^2(d_i+d_j)^2(d_i^2+d_j^2)
                       \le4\operatorname{Tr} C^{-4}.
$$
这里 $\tfrac12(d_i+d_j)^2(d_i^2+d_j^2)\le2(d_i^4+d_j^4)$。左侧为近似测度一阶矩的八倍，故 (1) 成立。若某些 $H_i=0$，同时给两窗加趋于零的正数，重复取测度极限即可。

对 (1) 用 Jensen 得到 (2) 第二个比较。第一个比较来自 $\log F_t(c)$ 在 $[-1,1]$ 上的凹性及其在一处的导数 $T(t)$。凹性由[两端角权的负实根逼近](shift.md#外端角权)立得。为核对导数，对 $\theta$ 在零处求两次导数，得
$$
   -\left.\frac{d^2}{d\theta^2}\log F_t(\cos\theta)\right|_{\theta=0}
                = t\mathbb E_t X_v-t^2\mathbb E_t Y_v^2
                = t^2\mathbb E_t Y_uY_v.
$$
最后一步再用 Ward 等式。$q>0$ 时 $D>0$，例如 $D=0$ 由一元乘积会使有界的 $X_H$ 具有非退化正态分布。

同样对每个 $-1\le c\le1$，令 $\tau_t(c)=\partial_c\log F_t(c)$。其在 $c>-1$ 满足
$$
             T(t)\le\tau_t(c)\le\frac{2}{1+c}T(t).
$$
因为单个角根贡献的比为 $(2+r)/(1+c+r)$。这说明 (2) 的右侧也给出以 $1-c$ 归一化后的压差和以 $\sin\theta$ 归一化后的力矩的同一正下界。

## 纵向的正定核

另取一份矩阵束，两个方向都在时间轴上，权分别为 $H,W$。仍以 $C,B$ 表示这份矩阵，置 $A=(I+B)/2$，故 $0\preceq A\preceq I$。给 $u,v$ 分别加实场 $\lambda,\eta$，配分的矩阵近似为
$$
                   \det(C+\mathrm i\lambda A+
                         \mathrm i\eta(I-A))/\det C .
$$
在 $\lambda=\eta=t$ 求两变量的对数混合偏导，置 $r_i=(c_i+\mathrm i t)^{-1}$，即得
$$
        L(t)=\lim \Re\left\{
           \sum_i [A(I-A)]_{ii} r_i^2
                   +\frac12\sum_{i,j} A_{ij}^2(r_i-r_j)^2\right\}.     \tag{4}
$$
核对时，右侧花括号等于
$\operatorname{Tr}[\operatorname{diag}(r) A\operatorname{diag}(r)(I-A)]$。有
$$
          r_i^2=d_i^2(1+\mathrm i t d_i)^{-2},\qquad
          (r_i-r_j)^2=(d_i-d_j)^2
               (1+\mathrm i t d_i)^{-2}(1+\mathrm i t d_j)^{-2}.
$$
其中 $(1+\mathrm i t d)^{-2}$ 是独立的两个均值一指数变量之和乘 $-d$ 的特征函数。实部对应对称化。(4) 因而是正定函数的逐点极限，仍正定。特别地 $|L(t)|\le L(0)=q$。对 (4) 在原点逐次求偶阶导数，已知每个有限近似有交替符号，故极限也有。

## 同向源的两个推论

若 $P(h)=\log\mathbb E e^{X_h}$，则
$$
        |P(u+v)-P(u)-P(v)|\le q .
$$
在 $[0,1]^2$ 上积分对数混合导数，对任意内部点 $(a,b)$ 用窗口 $au,bv$ 的 (4) 在 $t=1$ 处的界，除以 $ab$ 即得。还可在本文的射线上作任意阶系数比较，
$$
  0\le(-1)^k\kappa(X_u,X_v,\underbrace{X_H,\ldots,X_H}_{2k})
       \le (2k)!(2k+1)(k+1)(2k+3)\,
                     q (D/6)^{k/2}/3 .
$$
左边的多线性累积量是 $L^{(2k)}(0)$。右边在 (4) 中用四个均值一的指数变量之和的 $2k$ 阶矩
$(2k+3)!/3!$，并用 $\max |d_i|\le(\operatorname{Tr} C^{-4})^{1/4}$。同理，(1) 给出
$$
  0\le(-1)^k\kappa(Y_u,Y_v,\underbrace{X_H,\ldots,X_H}_{2k})
         \le (2k)!(k+1)\, q (D/6)^{k/2}.
$$
两组结论均允许重复点位，未假设有限正场中的纵向协方差逐项非负。
