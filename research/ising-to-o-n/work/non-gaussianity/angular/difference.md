# 带一根磁腿的相位差商只损失对数

用[分离合图标记矩 (1)](split.md)的模型及尺度。另取两根磁腿在相距至少 $\delta R$、直径至多 $L R$ 的窗口，要求其间全格 $G_{xy}\ge c g_R$。这在[普通上纪录](../clock/dipole.md#格点输入)成立。用格点边相位 $u$，记
$$
 I(u)=\sum_e u_e I_e,\qquad
 V(u)=\mathbb E_0 I(u)^2,\qquad
 D(u)=\sum_i\sum_{H\perp e_i}\sup_{e\pitchfork H}|u_e|,
$$
$I$ 为 Fourier 整数流，$\mathbb E_0,\mathbb E_{xy}$ 分别为真空与源 $x-y$ 下的概率期望。$H$ 取半整数格面，$u$ 有限支撑。令 $B^2=1+V(u)+D(u)^2$。先有
$$
  \boxed{\quad R^{-6}\sum_{x\in A,y\in B_1}
       \mathbb E_{xy}|I(u)|^{2-2/k}
            \le C (1+k)^8 B^2,\qquad k=2,3,\ldots .\quad}           \tag{1}
$$
$B_1$ 是第二窗，常数与 $u,k$ 无关。

确实，$\left|\mathbb E_{xy}I(u)\right|\le D(u)$ 由[逐面折叠 (4)](../../ward/source.md#一阶响应的有限差商)。令 $r=2-2/k$，用两份相同源流的独立差控制中心化的 $r$ 阶矩。按[相位读数 (4)](../../infrared/square.md#相位的三种读数)，
$$
 G_{xy}^2\,\mathbb E_{xy}^{\otimes2}|I(u)-I'(u)|^r
       =\mathbb E_0^{\otimes2}[p_{x-y}|I(u)+I'(u)|^r] .
$$
先在有限图求和，用[分离合图 (2)](split.md)和 Hölder 得右侧总和至多
$C R^6 g_R^2 (1+k)^8 (2V(u))^{r/2}$，其中方差先取有限图的值。固定 $R,u$ 过自由穷竭，特征函数和固定阶的矩可用有限支撑角变分传递，非整数阶也可在左侧先用截断。再用全格的下界，即得 (1)。

## 非零相位的差商

在相应键把 Gibbs 作用的角差加上 $s u_e$，用 $U_s$ 记相对原作用的指数，不另归一。取键方向使
$$
            U'_0=-J_R(u),\qquad J_R(u)=\sum_e u_e j_e ,
$$
$j_e=\beta\sin(\theta_{e^+}-\theta_{e^-})$。记
$$
    Q_s=(1-U_s)/s,\qquad
    X_R^a(f)=\frac{\sqrt2}{R^3\sqrt{g_R}}
                        \sum_x f(x/R)s^a_x,\qquad a\in\{1,2\}.
$$
$0<s\le1/2$。对分别支在两窗的有界测试，
$$
 \left|\langle(Q_s-J_R(u))X_R^a(f)X_R^b(g)\rangle\right|
            \le C B^2\|f\|_\infty\|g\|_\infty\, s^{1/2}.             \tag{2}
$$
将磁腿拆成角色，只有异号时有贡献。用 (1) 的 $k=4$ 和
$|1-e^{ir}+ir|\le C|r|^{3/2}$ 即得。可从对两窗内各对磁点先取绝对值的版本得到此式。

现在在一张**整格**反射面作反射范数 $\|Y\|_\theta^2=\langle (\theta\bar Y)Y\rangle$。设 $u$ 与 $g$ 同在一侧且不触该面，$g$ 与镜像的支撑满足上面的两窗条件。$u$ 可以与 $g$ 重叠。则
$$
    \boxed{\quad
        \| Q_s X_R^b(g)\|_\theta
          \le C B\|g\|_\infty(1+|\log s|)^4 .\quad}                 \tag{3}
$$
关键是 $u$ 与镜像的键集不交。两个 $U$ 的乘积是同一份自旋上两个相位同时改变，反射时相位按有向键搬运。展开 $(1-\theta U_s)(1-U_s)$ 并转到带磁源的箭头图，在同一个源流上所得乘子是
$$
            (1-e^{isI(\theta u)})(1-e^{isI(u)}).
$$
磁端取反号只需整体反向。该乘子的绝对值至多
$C s^r(|I(u)|^r+|I(\theta u)|^r)$，$1\le r\le2$。反射不改 $V,D$。用 (1) 及两端的 $G_{xy}\lesssim g_R$，取 $k=\max\{2,\lceil|\log s|\rceil\}$，除以 $s^2$ 即得 (3)。不含磁腿时相应的反射范数至多 $\sqrt{V(u)}$，直接用真空二阶矩即可。

## 连续测试上的费用

实际使用 $u_e=R^{-1}a_i(w_e/R)$，$w_e$ 为键中点，$a$ 是固定盒内光滑向量场。$D(u)\le C_L\|a\|_\infty$。记
$$
       b(R)=\widehat K_{00}(0,1/R,0)+2-2\cos(1/R)
$$
为[角流谱](../../ward/step.md#谱量与结论)，与二荷的 $b_R$ 不同。该页的频率上界 (11) 给
$$
                     V(u)\le C_L R b(R)\|a\|_{C^1}^2.               \tag{4}
$$
若 $R b(R)$ 在所考察的列上有界，则 (2) 的实位置误差为几何级小量，同时 (3) 的反射范数只按差商的二进级数作多项式增长。以下用它在一枚磁端的整个复时间半平面内取极限。这一步需要分离合图的阶数控制，固定一个 $k>2$ 给出的幂损失尚不够。
