# 环形自由域的一根绕线及方位偏置的准确费用

**条件推论，研究推导待复核。** 用[有孔自由域的长度律](terrain.md)，外荷表为空。取圆柱坐标 $(r,\theta,z)$。设 $D$ 为 $(r,z)$ 平面中有界连通 Lipschitz 域，$\overline D\subset\{r>0\}$，令
$$
       \Omega=\{(r,\theta,z):(r,z)\in D\},\qquad
             \omega=\frac{d\theta}{2\pi}.
$$
允许对整个几何作任意固定平移和旋转。对每一张实际格图要求精确绕线数 $q_R\in\mathbb Z$，即所有格键沿 $\omega$ 的净积分之和为 $q_R$。$n=1$ 时取 $q_R=q$ 固定；或取 $n\to\infty$，$q_R/n\to\lambda$。前一情形记 $\lambda=q$。任何整数最终都可指定，因一条严格内置的圆可按格路逼近且保持绕数一。取实际真空自由净流，$Y$ 除以 $n$，各格边按宏观线积分读数。

## 无偏置和最小半径

记 $r_*=\min_{\overline D} r$。则
$$
        -\lim\frac1{nL}\log\Pr(W=q_R)=2\pi \mu r_*|\lambda| .
                                                                    \tag{1}
$$
若 $\overline D$ 上取到最小半径的点唯一，记为 $(r_*,z_*)$，$C_*$ 是该半径和高度的正向圆，则
$$
             \boxed{\qquad
              Y\ \big|\ (W=q_R)\ \longrightarrow\lambda[C_*]
                       \quad\text{依概率}.
                 \qquad}                                           \tag{2}
$$
其弱或强分布拓扑的任意固定闭邻域之外都可取严格负的 $nL$ 指数上盖。实际格点无须落在这张边界圆上。例如可取 $D=\{(r-r_0)^2+z^2<a^2\}$，$0<a<r_0$，则 $r_*=r_0-a,\ z_*=0$。当 $n=1$ 时不必预先指定 $a_{2,R}$ 的极限值：逐子列选连续真空流聚点及相应系数，下面的最短圆和费用均相同，闭集负指数也由反例取子列得到。

确实 $\omega$ 在闭域上的最大模是 $1/(2\pi r_*)$，故绕数 $\lambda$ 至少需 $2\pi r_*|\lambda|$ 的总变差。固定整数版本中平方项读不到 $\omega$，要达到下界必须为零。取定向圆的 $\lambda$ 倍就可取等，$n=1$ 时为整数圈。若 $(r_*,z_*)$ 唯一且 $\lambda\ne0$，取等要求仅支在该圆上，沿带号的方位方向。散度为零使圆上的系数测度在角平移下不变，即为常数倍的弧长测度。$\lambda=0$ 时由零费用唯一性即得。同样的证明允许 $D$ 的最小半径集不是单点，此时只给出支在相应圆族上的同向转动不变测度。固定整数版本只允许 $|q|$ 条正向或反向圆的和。

## 真实方位偏置

取光滑 $F=f(r,z)e_\theta$，$e_\theta$ 是方位单位向量，$f$ 在闭域邻域内定义。记
$$
    c_\pm=\min_{\overline D} r(\mu\mp f),\qquad
             \lambda_\pm=\max(\pm\lambda,0).
$$
严格内区判据为
$$
            \inf_{a,\psi}\|F+a\omega+\nabla\psi\|_{L^\infty(\Omega)}
                   <\mu\quad\Longleftrightarrow\quad c_++c_->0 .
$$
沿每个方位圆平均，梯度积分为零，所以左边只需用常数 $a$ 最优。要有严格余量正好是 $-c_-<a/(2\pi)<c_+$。在此条件下，
$$
 \boxed{\begin{aligned}
   \lim\frac1{nL}\log\mathbb E
           [\mathbf1_{W=q_R}\exp\{nLY(F)\}]
      &= -2\pi\big(\lambda_+c_++\lambda_-c_-\big)\\
      &\quad +\mathbf1_{\{n=1\}}\pi a_2
         \int_D\left[(\partial_z f)^2+
                   \left(\frac{\partial_r(r f)}r\right)^2\right]r\,dr\,dz .
 \end{aligned}}                                                     \tag{3}
$$
固定整数情形的平方项沿给定 $a_{2,R}\to a_2$ 的列写。按原绕数条件化时，右端另加 (1) 的费用。

证明线性部分。对可行测度 $N$（固定整数时是其细线部分），把标量测度 $r^{-1}e_\theta\cdot dN$ 分成正负两项，质量记 $u_\pm$。则
$$
       u_+-u_-=2\pi\lambda,\qquad
       \mu\|N\|_{\rm TV}-N(F)\ge c_+u_++c_-u_- .
$$
条件 $c_++c_->0$ 使后一式最小值在只留一个方向时达到。对恰当定向的极小圆按 $\lambda$ 的模给权，等号成立。再按[自由域实偏置 (6)](terrain.md#实偏置和最短路)优化平方项，得到 (3)。若 $\lambda>0$ 且 $c_+$ 唯一取到，则偏置归一化后仍有与 (2) 相同的确定极限，只需换成 $c_+$ 的极小圆。固定整数时还须加上
$$
                   a_2\operatorname{curl}
                           (\mathbf1_\Omega\operatorname{curl}F).
$$
对 $\lambda<0$ 对称处理。$\lambda=0$ 的细线极小者为零。

若 $c_++c_-<0$，在所选极小圆上各加一条正负向，净绕数不变但有严格正的增益。反复叠加开集下盖即给 (3) 左端趋于正无穷。还可沿[体积判据](action.md#精确扇区内的体积判据)加强为
$$
       \liminf\frac{w^2}{L^3}\log\mathbb E
               [\mathbf1_{W=q_R}\exp\{nLY(F)\}]>0 .
$$
确实若该份对数 $P_L=o(L^3/w^2)$，可另取 $n'\to\infty$ 使 $\max(n,P_L/L)=o(n')$ 且 $n'w^2=o(L^2)$。读数 $nY=n'Y'$ 相同，$q_R/n'\to0$，以 $n'L$ 的下盖对一对相反定向的增益圆即得矛盾。等号 $c_++c_-=0$ 时只给 (3) 右端的下盖，体积尺度的对数除以 $L^3$ 趋零，可用内区缩小与二倍剂量粗界插值。
