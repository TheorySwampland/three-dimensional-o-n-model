# 两个动量消去二次接触后仍控制离点核

**原格推导，待复核。** 三维零场余弦 XY 的全格自由态，$0<\beta\le\beta_\chi$。常数在此范围一致，可以逐半径调温。沿用[谱记号](../bound/selection.md#判据)，$K$ 是真空整数流协方差，$N(l)=K_{00}(le_0)$，$U(l)=-K_{11}(le_0)$。设
$$
 x(t)=2-2\cos t,\qquad x_R=x(1/R),\qquad k(t)=\widehat K_{00}(0,t,0).
$$
由[单轴 Stieltjes 公式](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度)，在 $0<t\le\pi$ 上
$$
       k(t)=\int_{[0,\infty)}\frac{x(t)}{x(t)+\lambda}\,d\sigma(\lambda).
$$
定义
$$
 D(R)=\int\left(\frac{x_R}{x_R+\lambda}\right)^2 d\sigma(\lambda),
 \qquad d(R)=D(R)+x_R^2.
$$
这里 $D(R)$ 与磁轴值的对数平均无关。对 $R\ge1$，
$$
 D(R)\asymp k(1/R)-\frac{x_R}{x(2/R)}k(2/R).                       \tag{1}
$$
只须把两项在积分号下相减，$x(2/R)/x_R$ 在 $(1,\infty)$ 的固定紧区间内。式 (1) 右边不见任意倍数的原格二次项 $x(t)$。

## 结论

有固定常数 $C$，对全部整数 $R\ge1$，
$$
 \boxed{\qquad
 R^3 \sup_{|y|_\infty\ge R,i,j}|K_{ij}(y)|\le C d(R).
 \qquad}                                                           \tag{2}
$$
$y$ 取键中点差，有限格步变化可由放宽半径吸收。相同结论适用于任意固定阶格点差分，右边另付相应的 $R^{-1}$ 幂。原有[点态界 (8)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)用 $k(1/R)+x_R$。本页不要求该量相对 $d(R)$ 有界。

## 反设后的选尺度

按[同温度的两方向比较](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)及沿最大间距作中面反射，证明 $R^3 N(R)\le C d(R)$ 足够。因为
$$
 d(s)\le C\max(1,(R/s)^4)d(R),\qquad s,R\ge1 .
$$
各阶差分用同样的反射空带及[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)即可。

反设有一列 $(\beta,R)$ 使 $R^3N(R)/d(R)\to\infty$。每一项固定其温度，置
$$
    b_R(s)=\max(1,(R/s)^4)d(R),\qquad
    W=\sup_{s\in\mathbb N_{>0}} s^3 N(s)/b_R(s).
$$
原有点态界给 $s^3 N(s)\le C$，故 $W$ 有限且沿列趋无穷。取整数 $L$ 达到至少一半上确界，记 $a=W b_R(L)$。有
$$
        L^3 N(L)\ge a/2,\qquad d(L)/a\to0,\qquad
        s^3 N(s)\le a\max(1,(L/s)^4).                               \tag{3}
$$
由于 $b_R(L)\gtrsim L^{-4}$，必有 $L\to\infty$。按上面的两方向比较，在所有足够大距离 $s$，$U(s)$ 和一般方向有相同的第三式上界，右边乘固定常数。有限距离用有界性和 $aL^4\gtrsim W$ 补齐，包括同键。

按[两端紧性的空间部分](../../../ising-to-o-n/work/infrared/stiffness.md#两端紧性)再取列，
$$
         L^3 K_{ij}(\lfloor Lz\rfloor)/a\longrightarrow B_{ij}(z)
                         \quad(z\ne0) .
$$
这里及下文按各自的中点网格取整。离零紧集上有局部一致收敛以及各阶重标差分收敛。确实在两端留固定比例的反射空带后，每阶差分按谱锥多得距离的倒数，常数乘一固定倍率较小距离的轴值即可。核为实对称，满足格点有符号置换对称性的极限及离零散度为零。$-B$ 保留极向量的坐标与面对角反射正性，且
$$
 \|B(z)\|\le C (|z|^{-7}+|z|^{-3}),\qquad B_{00}(e_0)\ge1/2 .
$$
故由[守恒消去第八谐波](angular.md)，$B$ 对全部正交变换协变。这一步未用完整频率侧的紧性。

## 一层只漏掉库仑项

先读切向整层，$n\ge1$。写 $v=v(\lambda)\in(0,1]$ 为 $\lambda=(1-v)^2/v$ 的解。则
$$
 -\sum_{y\in\mathbb Z^2} K_{11}(n,y)
          =\int\frac{1-v}{1+v}v^n\,d\sigma(\lambda) .               \tag{4}
$$
这里时间为 $0$，面内方向为 $1,2$。由平移对称和立方群，所取轴的 Fourier 截面就是 $k$。每层在横向绝对可和，由原有三次点态界即可。将另两动量以 Fejér 核趋向零，按 $K$ 的有界乘子和离零连续性，对时间动量积分用支配收敛。因此可直接读 $k$ 的第 $n$ 个 Fourier 系数。对 $\lambda>0$ 用几何级数，零原子只给常数。交换积分由 $k$ 有界且 Stieltjes 核非负保证。

$n=\lfloor tL\rfloor$，$t>0$ 固定，右边核至多是 $C_t L^{-1}(x_L/(x_L+\lambda))^2$。例如取 $v=e^{-E}$，则 $(1-v)/(1+v)=\tanh(E/2)$，$\lambda=4\sinh^2(E/2)$，将 $L E$ 的固定幂及 $e^{2E}$ 以 $e^{-nE}$ 吸收即得。将 (4) 乘 $L/a$，由 (3) 右侧趋零。左侧可由三次远距界传递平面和，得到
$$
                    \int_{\mathbb R^2} B_{11}(t,y)\,dy=0 .          \tag{5}
$$

令 $\mathcal N(t)=B_{00}(te_0)$，$\mathcal U(t)=-B_{11}(te_0)$。由全旋转和散度
$$
 B(z)=-\mathcal U(r)I+
       (\mathcal N(r)+\mathcal U(r))\widehat z\widehat z^{\mathsf T},
 \qquad
       \mathcal U(r)=-\mathcal N(r)-r\mathcal N'(r)/2,
       \qquad r=|z|.
$$
把 (5) 的负值作极坐标积分，除以 $\pi$ 得
$$
 0=\int_t^\infty
       \left[r(\mathcal U-\mathcal N)+t^2(\mathcal N+\mathcal U)/r\right]dr
   =t^2\mathcal N(t)-\int_t^\infty r\mathcal N(r)\,dr .
$$
无穷端由三次界消失。求导得 $\mathcal N(t)=c t^{-3}$，$c\ge1/2$。所以只剩
$$
                  B_{00}(z)=\frac c2\,\partial_0^2 |z|^{-1}
                             \quad(z\ne0).                          \tag{6}
$$
这个分量在法向的切向整层检验中确实不可见。

## 两根轴排除库仑项

取一个实偶 $\varphi\in C_c^\infty(\mathbb R\setminus\{0\})$，满足
$$
          \int\varphi=1,\qquad \int p^2\varphi=\int p^4\varphi=0.
$$
可将同一个非负峰作三个不同正倍率的伸缩后解 Vandermonde 方程。记 $\psi(u)=\int\varphi(p)e^{ipu}dp$。考虑
$$
 \begin{aligned}
 T_L
   &=\frac1a\int\varphi(p)
        \big(\widehat K_{00}(0,p/L,0)-\widehat K_{00}(p/L,0,0)\big)\,dp\\
   &=\frac1a\sum_{x\in\mathbb Z^3} K_{00}(x)
                             \big(\psi(x_1/L)-\psi(x_0/L)\big).
 \end{aligned}                                                     \tag{7}
$$
每项固定 $L$ 时，和式逐轴成立，如 (4) 可作横向 Fejér 平均，轴向权快速下降。第二个乘子由守恒为零。对第一个用
$$
 k(p/L)=\frac{x(p/L)}{x_L} k(1/L)+O_\varphi(D(L))
 \quad(p\in\operatorname{supp}\varphi)
$$
即 (1) 同一核比较。消矩给 $\int\varphi(p)x(p/L)/x_L\,dp=O_\varphi(L^{-4})$。$k$ 一致有界，且 $a L^4\to\infty$，故 $T_L\to0$。

另一方面，括号在原点为 $O(|x/L|^6)$，与七次界相乘可积。远距每个厚度倍增壳 $|x|\asymp bL$，$b\ge1$，按其中任意一个 $\psi$ 的轴向快速下降求和，由 (3) 得贡献至多 $C/b$。故
$$
  \lim T_L=\int B_{00}(z)\big(\psi(z_1)-\psi(z_0)\big)dz=2\pi c .      \tag{8}
$$
最后一步可直接在 (6) 作球坐标。先固定球面方向 $v$，径向积分为
$\int_0^\infty(\psi(rv_1)-\psi(rv_0))\,dr/r=\log|v_0/v_1|$，因为 $\psi(0)=1$ 且无穷端为零。交换由刚才的绝对收敛保证。球面均匀概率下
$$
 \mathbb E(3v_0^2-1)\log|v_0|=2/3,\qquad
 \mathbb E(3v_0^2-1)\log|v_1|=-1/3
$$
由单坐标在 $[-1,1]$ 均匀及其余两坐标对称得到。代入即得 (8)，与 $T_L\to0$ 矛盾。这证明 (2)。
