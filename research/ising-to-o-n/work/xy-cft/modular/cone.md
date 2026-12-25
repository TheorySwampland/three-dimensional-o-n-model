# 整个未来锥的一枚实磁窗

**研究推导，待复核。** 现假设在三维自由 XY 的 $\beta_\chi$ 取得一份精确尺度协变磁场极限，$1/2<\Delta<1$。沿用[一次实投影](projection.md)的前提与记号。这里的关键是只用**一个固定源**，而且有不需要指定常数的长段版本。均未假设整个未来锥代数的真空分离性。

## 结论

取开放未来锥 $V=\{(t,y):t>|y|\}$，$U_s=e^{isD}$ 为伸缩酉群，约定 $U_s\phi(x)\Omega=e^{s\Delta}\phi(e^s x)\Omega$。取一次第一分量实测试 $f\in C_c^\infty(V)$ 非负非零，$\xi=\phi^1(f)\Omega$。令 $P$ 遍历两分量支在 $V$ 内的形式自伴磁多项式，定义

$$
 q_V(x)=\sup_{P\Omega\ne0}
       \frac{|\Im\langle x,P\Omega\rangle|^2}{\|P\Omega\|^2},
 \qquad
 q_1(x)=\sup_{g\in C_c^\infty(V,\mathbb R),\ \xi_g\ne0}
       \frac{|\Im\langle x,\xi_g\rangle|^2}{\|\xi_g\|^2}.                \tag{1}
$$

固定非零实 $h\in C_c^\infty(\mathbb R)$，不除长度地取
$$
                 x_L=\int h(s/L)U_s\xi\,ds .
$$
以下三条等价，任一条均推出同一个极限的全部磁矩共形。

* 固定源的一个数 $q_V(\xi)$ 等于二点数值 $q_1(\xi)$。
* 沿某列 $L\to\infty$，$q_V(x_L)=o(L)$。
* 任意 $x$ 在第一分量一次空间内时，整个未来锥自伴词的实投影与一次实投影相同，即 $p_E x=p_1x$，其中 $E,E_1$ 分别是 (1) 中两类实测试向量的实闭包。

事实上 $\|x_L\|^2\sim c_{f,h}L$，$c_{f,h}>0$，而 $q_1(x_L)=O(1/L)$。要么 $q_V(x_L)=q_1(x_L)$，要么 $q_V(x_L)/L$ 收敛到严格正数。检验中的上确界允许词长、支撑和系数都随 $L$ 变化。把每个固定词分开送极限会漏掉所需的一致性。

## 未来锥的一次空间

坐标 $x=e^\tau v$，$v\in\mathbb H^2$。在 $\mathcal H_1$ 上，$e^{\tau\Delta}\phi^1(e^\tau v)\Omega$ 的核仍然是[双锥的核 (4)](projection.md#一次空间的模流只用二点)。$E_1$ 循环，且它的辛补含 $e^{i\pi\Delta}$ 乘支在过去锥内的一次实向量，因为负时间二点边值的相位是 $e^{-i\pi\Delta}$。这些向量的复张成稠密，故 $E_1$ 分离。故而由同一条带计算，

$$
     \delta_1=e^{-2\pi D}|_{\mathcal H_1},\qquad
     J_1\phi^1(x)\Omega=e^{i\pi\Delta}\phi^1(-x)\Omega
                         \quad(x\in V).                              \tag{2}
$$

第二式按实涂抹理解。与未来锥的一次词配对，双曲时间加 $i\pi$ 时 $\cosh$ 的差变和，正好消去所写相位。由 (2)，若第三条成立，则 $E$ 与 $e^{i\pi\Delta}\phi^1(-x)\Omega$ 的配对为实数。平移锥尖到单位双锥的下端点就得到[类时相位检验](phase.md#一枚外腿)的过去版本，时间反演给未来版本。因此第三条推出全词共形。

## 可有复退化部

在全空间令 $\mathcal R=E\cap iE$，$E_0=E\cap\mathcal R^\perp$。有 $E=\mathcal R\oplus E_0$，$E_0$ 在 $\mathcal R^\perp$ 内标准，因为 $E+iE$ 稠密。记 $T(a)$ 为时空平移。对未来方向 $a$，$T(a)E\subset E$，故 $T(a)\mathcal R\subset\mathcal R$。若 $v\in\mathcal R$、$w\perp\mathcal R$，$\langle w,T(ta)v\rangle$ 在 $t\ge0$ 为零，正能量的半平面解析唯一性给全实轴为零。于是 $\mathcal R$ 约化所有平移。洛伦兹群和伸缩群直接保持 $E$ 与 $\mathcal R$。

在 $\mathcal R^\perp$ 内记 $\delta_{E_0}^{-is/(2\pi)}=e^{isK}$。由[实标准子空间的 Borchers 定理](https://arxiv.org/pdf/1806.04967#page=9)，对所有未来方向成立
$$
          e^{isK}T(a)e^{-isK}=T(e^s a).
$$
两次取差即涵盖任意平移，参看 [Ising II 的未来方向化约](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/Domain/FutureBorchers.lean)。代数版中需要标准性的地方，这里只在已去掉 $\mathcal R$ 的实空间上用。$U_s$ 及保持时间方向的正洛伦兹变换保持 $E_0$，故与 $K$ 强对易。于是 $W=K-D$ 的谱投影与平移、洛伦兹及伸缩群全都对易。约定在 $\mathcal R$ 上给 $W$ 一个附加谱点 $\infty$。

## 只剩一个概率测度

由纯幂二点，$\mathcal H_1$ 等同于标量谱空间
$$
      L^2\big(V,\ c_\Delta(p_0^2-|\mathbf p|^2)^{\Delta-3/2}d^3p\big).
                                                                         \tag{3}
$$
这由正频核 Fourier 表示得到，也可直接在正虚时间验证。所写测度在锥边局部可积，洛伦兹不变，伸缩次数 $2\Delta$。其 Fourier–Laplace 变换在纯虚未来方向由这两条性质决定，调一次正常数即和 (1) 的二点延拓相同，全管域由唯一性确定。测试的 Fourier 限制张成稠密空间。平移乘角色，因此同时与平移对易的有界算子在此标量空间上是乘子。再与洛伦兹和伸缩对易则为常数，因为后两群在 $V$ 作用传递，测度与光滑体积相互绝对连续。

所以将 $W$ 的每个谱投影**压缩**到 $\mathcal H_1$ 就得到标量 $\nu(A)$ 乘恒等，$\nu$ 是 $\mathbb R\cup\{\infty\}$ 上的概率测度。无需 $W$ 事先保持 $\mathcal H_1$。对任意 $x\in\mathcal H_1$，设 $\rho_x$ 为 $D$ 在该向量上的谱测度。由 $D$ 保持 $\mathcal H_1$，$(D,W)$ 的联合谱测度恰为 $\rho_x\otimes\nu$。先在谱矩形上插入一次空间的投影即得。

记 $b(s)=\tanh(\pi s)$，$b(s+\infty)=1$。对 $x\in E_1$，实投影公式及复退化部给
$$
 p_E(ix)=i b(D+W)x,\qquad p_1(ix)=i b(D)x .
$$
因此
$$
 \begin{aligned}
 q_V(x)&=\iint b(s+u)^2\,d\rho_x(s)d\nu(u),\\
 q_V(x)-q_1(x)&=\iint |b(s+u)-b(s)|^2\,d\rho_x(s)d\nu(u).               \tag{4}
 \end{aligned}
$$
第二式使用嵌套实投影的勾股等式。$b$ 严格递增且有限点达不到 $1$，故**任何** $0\ne x\in E_1$ 的无增益都等价于 $\nu=\delta_0$。此时两实投影在 $E_1+iE_1$ 相同，稠密性给第三条。

## 对数长段的方差

在 (3) 中取 $p=rv$，测度是常数乘 $r^{2\Delta-1}dr\,dv$，$dv$ 为双曲面积。以 $\log r$ 作 Fourier 变换，$\rho_\xi$ 的密度 $m_f(s)$ 是常数乘

$$
       \int_{\mathbb H^2}
       \left|\int_0^\infty r^{\Delta-is-1}\widehat f(rv)\,dr\right|^2 dv,
 \qquad \widehat f(p)=\int e^{i(p_0 t-\mathbf p\cdot y)} f(t,y)\,dt\,dy .
$$

内层绝对值一致受 $C_f v_0^{-\Delta}$ 控制，因为 $\widehat f$ 快降。该界在 $\mathbb H^2$ 上平方可积，所以 $m_f$ 有界连续。在 $s=0$，先加 $e^{-\epsilon r}$ 再去掉，内层等于
$$
  e^{i\pi\Delta/2}\Gamma(\Delta)
              \int (v_0t-\mathbf v\cdot y)^{-\Delta}f(t,y)\,dt\,dy ,
$$
模严格正。由谱定理 $d\rho_{x_L}=L^2|\widehat h(Ls)|^2m_f(s)ds$。于是
$$
 \frac{\|x_L\|^2}{L}\to m_f(0)\int|\widehat h|^2,\qquad
 \frac{q_V(x_L)}{\|x_L\|^2}\to\int b(u)^2d\nu(u).                        \tag{5}
$$
用 $|b(s)|\le\pi |s|$ 同样得 $q_1(x_L)\lesssim L^{-1}$。式 (5) 的右侧为零恰是 $\nu=\delta_0$，证明第二条的等价性。

## 模谱偏移的矩

尚有一个刚性约束。$r_*=\nu(\{\infty\})$ 时，若 $r_*<1$，去掉复退化部后的条件律满足
$$
        \int_{\mathbb R}e^{-2\pi u}\,d\nu(u)=1-r_* .                    \tag{6}
$$
对 $x\in E_1$，真实部有 $\|e^{-\pi K}\mathbf1_{\mathcal R^\perp}x\|^2=(1-r_*)\|x\|^2$，一次空间有 $\|e^{-\pi D}x\|^2=\|x\|^2$，由联合谱乘积即得 (6)。所以实际偏移有条件均值非负，允许正无穷，且均值为零时有限部必集中在零。仅有 (6) 无法去掉退化部或非零波动。要从格点得到无额外输入的共形性，还须控制 (5) 的分子。
