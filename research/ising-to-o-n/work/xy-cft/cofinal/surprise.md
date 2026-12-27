# 条件信息割线只按边缘的小本征值计费

**研究推导，待复核。** 改进[三槽的一阶式 (1)](triple.md#只按第一槽阶数计费)。若读数由有限次磁场作用产生，可用输出的小本征值尾取代矩阵的阶数。这里先给与模型无关的版本。

## 矩阵结论

令 $C(\rho)=I_\rho(X:Y\mid Z)$，$G_\rho$ 表在任一共同纯化 $\xi$ 上的中心化熵梯度，即
$$
     G_\rho=
     (-\log\rho_{XZ}-\log\rho_{YZ}+\log\rho_Z+
                  \log\rho_{XYZ}-C(\rho))\xi.
$$
边缘对数在支撑的正交补置零。取 $r>2$ 和 $M\ge1$。对两个矩阵态 $\rho,\sigma$ 要求下列五份边缘 $\tau$ 满足
$$
     \boxed{\quad
               (\operatorname{Tr}\tau|\log\tau|^r)^{1/r}\le M,
         \qquad Y,\ XZ,\ YZ,\ Z,\ XYZ .
          \quad}                                                     \tag{1}
$$
可以同时交换 $X,Y$。置
$$
              a=\frac{r}{2(r-1)},\qquad
              b=1-a,\qquad q=2-\frac2r=\frac1a .
$$
对任意共同纯化 $\xi,\zeta$，记 $u=\|\xi-\zeta\|$。有
$$
     \begin{aligned}
             \|G_\rho\|&\le C_r M^a C(\rho)^b,\\
     |C(\sigma)-C(\rho)-2\operatorname{Re}
                    \langle G_\rho,\zeta-\xi\rangle|&\le C_r M u^q .
     \end{aligned}                                                   \tag{2}
$$
故当 $C(\rho),C(\sigma)\le t$ 时
$$
       \boxed{\quad
         |C(\sigma)-C(\rho)|
            \le C_r\min\{t,\ M^a t^b d_{\rm B}(\rho,\sigma)\}.
                    \quad}                                          \tag{3}
$$
确实取最优纯化，$u\le(t/M)^a$ 时 (2) 的余项由一次项上盖控制，否则直接用 $t$。无需共同满秩。

## 预解积分只截相对频率

把两份普通信息写成 $I(Y:XZ)$ 和 $I(Y:Z)$。每一份令 $f$ 为联合态、$g$ 为相应边缘积。取[真实边缘的相对谱](score.md#真实边缘乘积的相对谱)
$$
      \Pr(\lambda,\mu)=\lambda\operatorname{Tr}p_\lambda q_\mu,\qquad
              L=\log(\lambda/\mu).
$$
这里 $p_\lambda,q_\mu$ 分别是 $f,g$ 的非零谱投影。因 $g$ 由两份边缘张量相乘，$-\log\mu$ 在这张谱表的分布等于在 $f$ 上联合测量两份边缘负对数再加总。各自的 $r$ 次矩由 (1) 控制，故 $\|L\|_{L^r}\le3M$。

用[预解读数](score.md#同一份预解读数)，在同一纯化上把小代数读数嵌入大代数。其差的平方在对数参数 $v\in\mathbb R$ 的积分上至多 $C(\rho)$，同[三槽梯度 (2)](triple.md#只按第一槽阶数计费)。故积分限于 $|v|\le R$ 所得向量范数至多 $\sqrt{2R C(\rho)}$。说明截断误差。每端的预解读数扣去 $(1+e^v)^{-1}\xi$，在正交向量 $q_\mu p_\lambda\xi$ 上的系数是
$$
                       (1+e^{v-L})^{-1}-(1+e^v)^{-1}.
$$
对 $v$ 的全积分为 $L$，即得相应两份对数之差作用在 $\xi$ 上。在 $|v|>R$ 上的积分绝对值至多
$|L|\mathbf1_{|L|>R/2}+4e^{-R/2}$，因为系数在 $v$ 上同号。按谱表取二范数，$R\ge1$ 时总误差至多 $C_r M^{r/2}R^{1-r/2}$。居中不增范数。对 $0<C(\rho)\le M$ 取 $R=M(M/C(\rho))^{1/(r-1)}$ 即得 (2) 首行。零值时送 $R$ 至无穷，$C(\rho)>M$ 直接由 (1) 控制。

## 纯化上的一次余项

对一份边缘，把两份纯化写成矩阵 $A,B$，于是 $\|A-B\|_2=u$。边缘熵为 $F(A)=\sum_i f(s_i(A))$，$s_i$ 是奇异值，
$f(x)=-x^2\log x^2$。取偶光滑截断 $\theta$，零附近为零，$|x|\ge1$ 时为一。以 $f_R(x)=f(x)\theta(e^{R/2}x)$ 作近似，$R\ge1$。在 $[-1,1]$ 有 $\sup |f_R''|\le C R$。

将 $A$ 嵌为自伴矩阵的上非对角块，下非对角块置 $A^*$。对应迹函数的一半就是 $F_R(A)$。导数为 $f_R'$ 的函数演算与改变量作迹配对，这由一致逼近一阶导数的多项式得到。梯度差的二范数至多 $C R u$，因为对两份自伴块矩阵的谱投影 $p_i,q_j$ 将二范数平方写成
$\sum_{ij}|f_R'(\lambda_i)-f_R'(\mu_j)|^2\operatorname{Tr}p_i q_j$ 即可。因此 $F_R$ 的一阶余项至多 $C R u^2$。

对于 $F-F_R$，函数值在两端都至多 $M^r R^{1-r}$，梯度范数至多 $C M^{r/2} R^{1-r/2}$。这在各端直接用 (1) 及
$|(f-f_R)'(x)|\le C|x||\log x^2|\mathbf1_{x^2<e^{-R}}$。取 $0<u\le1$ 时 $R=M u^{-2/r}$ 即得 $O_r(Mu^q)$。$u>1$ 可直接用 (1)。四项相加，纯化梯度中的单位算子相消，再由
$2\operatorname{Re}\langle \xi,\zeta-\xi\rangle=-u^2$ 计入居中误差，因 $C(\rho)\le4M$，即得 (2) 次行。
