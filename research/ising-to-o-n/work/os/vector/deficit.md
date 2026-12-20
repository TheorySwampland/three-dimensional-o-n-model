# 同点无迹二次场的严格四点亏损

取[唯一三点振幅](ray.md)的有序态，$N\ge5$。记
$$
   K=\nu(Y_0^2),\qquad H=\operatorname{Var}_\nu X_0,\qquad
   c_4=\nu(Y_0^2 Z_0^2),\qquad a=a_T>0 .
$$
则唯一三点振幅还满足
$$
 \boxed{\quad
   0<\frac{\gamma}{a^2}
       \le 1-
         \left(
          \frac{2K-H}{(N+1)\sqrt{K^2-c_4}+2m\sqrt{2K}}
         \right)^2
       <1 .
 \quad}                                                               \tag{1}
$$
因此[固定中间点的四点和](ray.md#一个四点后果)在非负非零的两只测试上都有严格负极限，且可以独立送两条腿的尺度。此处一个 $Y$ 与一个 $Z$ 固定在同一点；该亏损与宏观的横向自旋场为高斯相容。

## 同一个平方根控制两个偏差

写
$$
    \lambda=\frac{L_Z(X_0Z_0)}{I a},\qquad
    r=\frac{L_Z(Y_0^2 Z_0)}{I a},\qquad
    d=\sqrt{1-\gamma/a^2}.
$$
由[剪切矩阵](ray.md#剪切矩阵)中原点向量与归一远处向量的 Cauchy 不等式，
$$
                           |K-r|\le\sqrt{K^2-c_4}\ d .                 \tag{2}
$$
具体地，取光滑紧支、非负、立方对称的 $f$，$J(f)=1$。对 $M(\delta_0,f_R)$ 取极限，得到 $a(K-r)$；两个平方范数分别为 $K^2-c_4$ 和趋于 $a^2-\gamma$ 的 $M(f_R,f_R)$。[单个自由场腿](nested.md#先让另一测试窗固定)及平移积分允许固定原点先取该极限。

另有
$$
                          |m-\lambda|\le\sqrt{2K}\ d .               \tag{3}
$$
在有限非负同轴场图上加 $t Y_b$，其中 $b$ 是任意实有限支撑权，$Y_b=\sum_i b_iY_i$。由[余维二支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)在原点的 $Y$ 列，
$$
       \operatorname{Cov}_t(X_0,Y_0)^2+
          \operatorname{Var}_t(Y_0)^2
                \le \nu_t(Z_0^2)^2.
$$
展开至 $t^2$，有
$$
     \operatorname{Cov}(X_0,Y_0Y_b)^2\le 2 K\,M(b,b).
$$
这里的 $M$ 用相应有限图的横向核定义，因为
$\tfrac12\nu((Y_0^2-Z_0^2)Y_b^2)=\nu(Y_0 Z_0 Y_b Z_b)$，可以直接在两条横轴上旋转四十五度验证。也见[三点半正定核 (5)](../../embedding/association/response.md#保留另一列和逐点误差)。传到有序态，置 $b=f_R$，左侧趋于 $a^2(\lambda-m)^2$，即得 (3)。

## 同点球面约束

在 $X_0$ 上定义一份概率
$$
                       P(F)=\frac{L_Z(Z_0 F(X_0))}{I a}.
$$
非负性来自给定除 $Z$ 外的坐标后 $Z$ 符号二点非负，先在有限正场图使用即可。对连续函数的正泛函已足够，总质量由 $L_Z(Z_0)=I a$ 给出。其均值为 $\lambda$。所有区别于 $Z$ 的横轴对 $L_Z(Z_0 Y_0^2)$ 贡献相等，$L_Z(Z_0^3)$ 则是该量三倍，因为 $L_Z$ 另含一条远处 $Z$ 腿。故将球面等式乘 $Z_0$ 后读出
$$
                    1-(N+1)r=P(X_0^2)\ge\lambda^2 .
$$
另一方面原态满足 $1-(N-1)K=m^2+H$。因此由 (2)、(3)，
$$
 2K-H\le (N+1)(K-r)+m^2-\lambda^2
      \le\big((N+1)\sqrt{K^2-c_4}+2m\sqrt{2K}\big)d .
$$
最后用 $0<K$ 及 $H\le K$（同一点的协方差支配）和[严格正下界](vertex.md#结论)，即得 (1)。
