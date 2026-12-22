# 随机高频实场和正交混合的近端矩阵

**研究推导，待复核。** 在[中段硬势](middle.md)的 W、牛顿核 $G(x)=1/|x|$、$1<\rho<3/2$ 的可积二荷列上，固定 $N\ge3$。此处保留一个**任意固定**的实纵场 $X_b$，$b$ 光滑紧支，允许变号及 $b=0$。$X,Y,Z$ 三色已含 $\sqrt2$，磁窗、二次窗和实际时间按[分段命中](split.md)。本页给一个不依赖于大正纵场的近端等式，并保留末图磁二次响应。

## 窗和核

取 $r\downarrow0$，在固定有界域内放 $M\le C r^{-3}$ 个中心 $c_i$，间距至少 $4r$。用固定的实光滑窗 $P,J$，均支于单位球内部，令
$$
 \begin{gathered}
     p_i(x)=rP((x-c_i)/r),\qquad F_i=-\Delta p_i/(4\pi),\qquad
     \psi_i(x)=r^{-1}J((x-c_i)/r),\\
     G*F_i=p_i,\qquad
     G(F_i,F_j)=\lambda_i\delta_{ij},\quad
     \lambda_i=\|\nabla p_i\|_2^2/(4\pi)\lesssim r^3 .
 \end{gathered}                                                     \tag{1}
$$
可以将 $\psi_i$ 再乘一个固定光滑窗，也可对不同中心选一致有界的这类母窗。这里 $G(k,l)=\int k(G*l)$。场和测试始终先在连续空间制作，再以相应单位采到格点。

固定非负光滑紧支窗 $g,\phi$。以 $\mu^b_{gh}$ 表纵场 $X_b$ 下两端为 $g,h$ 的普通桥。末端 $h$ 可有号，按端点线性延拓。路径测度由零场桥乘上余图纵场配分和原图纵场配分的比得到。在末图再抽一份带同一 $X_b$ 的物理自旋，记全体积分为 $\mathfrak M_h$，首端 $g$ 省略。取任意非负格点势 $v$，可任意强或在某集上无穷，定义
$$
      A=\int_0^T W_s(v)\phi(I_s)\,ds,\qquad
      B_j=\int_{0<s<u<T}W_s(v)\phi(I_s)\psi_j(I_u)\,ds\,du .
$$
$W_s(v)$ 只作用于第一次标记以前，按原时间单位。再记末图读数
$$
   \xi_i=X(F_i)-G(F_i,b),\qquad
          S_r=\frac1{2r}\sum_l(\xi_l^2-\lambda_l).
$$
对下列两个 $M\times M$ 实矩阵，
$$
 \begin{aligned}
    C_{ji}
        &=\mathfrak M_{F_i}(B_j)
                    -\alpha\mathbf1_{i=j}\mathfrak M_{p_i\psi_i}(A),\\
    E_{ji}
        &=\mathfrak M_{F_i}(S_r B_j)
                      +\frac1r\sum_{l\ne i}
                                    \mathfrak M_{F_l}(\xi_l\xi_i B_j),
 \end{aligned}
$$
有
$$
      \boxed{\quad
        \lim_{r\downarrow0}\limsup_R\sup_v
                          \big(\|C\|_1+\|E\|_1\big)=0 .
      \quad}                                                        \tag{2}
$$
$\|\cdot\|_1$ 是奇异值之和，格距上极限含先取偶周期图穷竭。尤其允许 $v$ 测试真实首切口以前是否已碰到一片给定格点集。对 $C$ 可在任意子集上将对角误差先取绝对值再求和，也能逐个为不同小胞选择一个互异的远端再求绝对误差。$E$ 读的是这类换端在末图高频磁二次读数下的响应。

## 随机纵场的线性预测

取任意实算子范数至多一的矩阵 $U$，取独立公平符号 $\sigma_i$。记
$$
    F=\sum_i\sigma_i F_i,\qquad
    p=G*F,\qquad
    \psi=\sum_j (U\sigma)_j\psi_j,\qquad
    t=L/\sqrt r,\qquad H=b+tF ,
$$
$L\ge1$ 先固定。此处 $t$ 是加在固定背景以外的参数。记原图在 $X_H$ 下为 $\langle\,\cdot\,\rangle_H$。由[线性预测](../longitudinal/learn.md#线性预测只读一项)的同一磁链计算，
$$
 \begin{aligned}
  \lim_R\left\langle
       \left(D_{XZ}(\psi)/t-\alpha Z_{(G*H)\psi/t}\right)^2
                                      \right\rangle_H
                    &=t^{-2}\lim_R\langle D_{XZ}(\psi)^2\rangle_0,\\
       D_{XZ}(\psi)&=m_R^{-1}\sum_i\psi(i/R)X_i Z_i .
 \end{aligned}                                                       \tag{3}
$$
确实每个 $D_{XZ}$ 只能接一枚纵端，余下的 $Z$ 磁配对恰与线性项相消，剩纯张量项。固定 $r,L$ 时只有有限多个源，变号纵源按[有号换端](../longitudinal/signed.md)取格距极限，无须对任意大场声称格点上的误差一致。

对符号取均值。单一 $\psi_i$ 的纯张量二阶极限至多 $C r^2$，因为[磁链 (3)](../tensor/apply.md#结论)给二荷核至多 $C|x-y|^{-2}$。$\mathbb E_\sigma(U\sigma)(U\sigma)^{\mathsf T}\preceq I$，故 (3) 右侧平均至多 $C M r^2/t^2\lesssim L^{-2}$。同理，$Z_{(G*b)\psi}/t$ 的二阶极限平均至多 $C M r^3/t^2\lesssim t^{-2}$。只给 $Y$ 轴施加 $v$ 的[删圈](../twoplane/tilt.md#横向分量逐点不动)保留 $X,Z$ 的联合律。读数 $Y_gD_{YZ}(\phi)$ 在这份删圈后的二阶矩仍由原图的横向全矩上控，其格距极限与 $H$ 无关。虽然纵源变号，横向路径固定后剩余的纵向配分仍为正，故这个比较不要求把 $H$ 换成 $|H|$。

于是如[硬势换端 (1)](split.md#在最后一段借纵色)，
$$
  \mathbb E_\sigma\left\{
      \int B_{\psi}\,d\mu^H_{g,F+b/t}
                  -\alpha\int A\,d\mu^H_{g,p\psi}
                    \right\}=O(1/L) .                              \tag{4}
$$
$B_{\psi}=\sum_j(U\sigma)_j B_j$。此处 $O(1/L)$ 表格距绝对误差上极限，常数不依赖 $r,L,U,v$。事实上 (3) 的 $X$ 腿接到一根纵源 $H/t$，最后一段端窗正是 $F+b/t$。对固定 $r$ 也可先在格点选择 $U$，取收敛子列后使用上述有限维计算。

## 混合密度及一次修正

在每条桥的末图仍按 $X_b$ 读磁腿。把 (4) 各项写回 $\mathfrak M$，每份积分只多乘
$$
                 \exp\left(t\sum_l\sigma_l\xi_l
                                          -\tfrac12t^2\sum_l\lambda_l\right)
                                                                    \tag{5}
$$
及一个趋于一的确定数。后者来自原图磁场的配分比，用 W 和固定实场指数矩即可。各 $\xi_l$ 在正的 $\mathfrak M_w$ 下，$w$ 为固定非负磁窗，边缘在格距极限是独立中心高斯，方差为 $\lambda_l$，另乘桥质量 $G(g,w)$。这是[混合密度 (1)](../driven/mix.md#混合密度)的正交表示，将完整桥染成 $Y$，$X$ 源全部留在余图，原图的 $Y_gY_w$ 与 $X$ 场在极限独立。任何有限组线性指数乘固定阶多项式的矩都可传递。以下 $L^p$ 估计指在这个极限高斯律下，$p<\infty$ 固定。可取 $w$ 在所用全部小胞和 $b$ 的支撑上至少为一。

记
$$
 D=\prod_l e^{-t^2\lambda_l/2}\cosh(t\xi_l),\qquad
                            \tau_l=\tanh(t\xi_l).
$$
将 (5) 对符号平均得到 $D$，若再乘 $\sigma_i(U\sigma)_j$，得到
$$
    D\left\{ U_{ji}+\tau_i(U\tau)_j-U_{ji}\tau_i^2\right\}.           \tag{6}
$$
当 $r\downarrow0$、$L$ 固定，有
$$
 \begin{aligned}
      \|D-1-L^2 S_r\|_p&=O_{p,L}(r),&
                   \|D-1\|_p&=O_{p,L}(\sqrt r),\\
       \|\tau_i\|_p+\|(U\tau)_j\|_p&=O_{p,L}(r),&
       \|\tau_i-t\xi_i\|_p+\|(U(\tau-t\xi))_j\|_p&=O_{p,L}(r^3).
 \end{aligned}                                                       \tag{7}
$$
确实 $\|S_r\|_p=O_p(\sqrt r)$，由独立中心平方和的偶矩展开。$\log D-L^2 S_r$ 的绝对值至多 $C\sum_l |t\xi_l|^4$，其 $p$ 范数至多 $C_{p,L}M r^4=O_{p,L}(r)$。且 $\log D\le L^2S_r$，后者的固定指数矩由高斯平方变换的乘积在充分小 $r$ 时一致有界。用指数的一阶余项即得首行。次行用双曲正切的三阶余项；不同坐标独立对称，故给定各绝对值后以公平正负号展开偶矩，线性组合只付行的二范数。

由 (6)–(7)，在每个 $i,j$ 有
$$
  D\mathbb E_{\sigma\mid\xi}[\sigma_i(U\sigma)_j]
     = U_{ji}(1+L^2 S_r)
               +\frac{L^2}r\sum_{l\ne i}U_{jl}\xi_i\xi_l
               +U_{ji}\,\mathcal R+\mathcal R_{ij},                 \tag{8}
$$
其中条件符号测度是按 (5) 归一后的乘积律，$\|\mathcal R\|_p\lesssim_{p,L}r$，$\|\mathcal R_{ij}\|_p\lesssim_{p,L} r^{5/2}$。后一项的最大值可在 $L^p$ 中以 $C_{p,L,\epsilon}r^{5/2-\epsilon}$ 控制，因可先在更高矩估计再对至多 $C r^{-6}$ 项求和；$(U\tau)_j$ 的最大值同理。特别由 $D-1$ 的估计，固定背景桥与加 $tF$ 后按符号混合的桥对任何有界路径实验的差趋零。此处的 (8) 还保留了分别依赖两个符号的测试。

## 小胞求和

用 $w_i$ 表第 $i$ 胞的指标，$w$ 如前。对任意非负时间窗 $\varphi$ 仍用 $L(\varphi)$ 记其全程定标时间。在 $\mathfrak M_w$ 下这些时间的任意固定阶矩有界。可用[有号实场的绝对矩](../longitudinal/signed.md#指定圈与主路的绝对矩)，只读一条横向桥时按横向二次标签的全矩上控。令 $z$ 为真实末端的定标位置。另有
$$
     \limsup_R\mathfrak M_w[\mathbf1_{\{z\in C_i\}}L(w_j)]
                   \lesssim\frac{r^6}{r+|c_i-c_j|},                 \tag{9}
$$
其中 $C_i$ 为相应小胞。确实一访用 $Y,Z$ 两横色，极限与 $b$ 无关，积分密度为 $\alpha(G*g)(y)G(y-z)w(z)$。可用加厚胞上的光滑非负上包络。于是
$$
  \limsup_R\left\{\mathfrak M_w
       \left[\frac1{r^2}\sum_{i,j}|U_{ji}|
           \mathbf1_{\{z\in C_i\}}L(w_j)\right]\right\}
                                                    \lesssim r^{-1/2}.
$$
这是按 $i$ 求和，每列 $U$ 的二范数至多一，而 $\sum_j(r+|c_i-c_j|)^{-2}\lesssim r^{-3}$。中括号内的非负量另有逐路径上界 $C r^{-2}L(w)$。因此即使再乘 $L(\phi)$ 和一个固定高矩均有界的读数，也只多付 $r^{-\epsilon}$，对任意 $\epsilon>0$ 成立，由 Hölder 插值即可。

现在在 (4) 的 $F$ 项代入 (8)。绝对值换 $|F_i|\le C r^{-1}w_i$ 和 $|B_j|\le C r^{-1} L(\phi)L(w_j)$。含 $\mathcal R$ 的误差由上一段至多 $C_{L,\epsilon} r^{1/2-\epsilon}$。含 $\mathcal R_{ij}$ 的误差直接用最大值和 $r^{-2}$ 的粗界，也是 $O_{L,\epsilon}(r^{1/2-\epsilon})$。$b/t$ 项的符号平均因子是 $D(U\tau)_j$，用 (7)、最大值界及 $r^{-1}/t$ 后同样趋零。右边 $p\psi$ 只保留同胞 $p_i\psi_i$，有一致上界且支撑不交，所以 (6) 中只需留下 $U_{ii}$，其余在积分中趋零。

综上，对每个固定 $L\ge1$，
$$
       \limsup_{r\downarrow0}\limsup_R\sup_{v,U}
              \left|\sum_{j,i} U_{ji}(C_{ji}+L^2 E_{ji})\right|
                                      \lesssim 1/L .
$$
$C,E$ 都不依赖 $L$。将同一式再用于 $2L$，相消并送 $L\to\infty$，以算子范数与迹范数的对偶即得 (2)。不能先在有号端窗上取绝对值再尝试以 $\|D-1\|_2$ 一项消去整个混合密度；(9) 的 $r^{-1/2}$ 正好会耗掉这份节省。

本页只把同胞融合及其一个末图响应放回固定场。它还没有在固定场下识别整条桥的占用律或把硬命中与正定标时间强制等同。
