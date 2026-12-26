# 时间零磁通与能量二次型

**研究推导，待复核。** 在[连续带荷表示](sector.md)上将[谱区间的磁能下界](cost.md#对任一时间零测试的下界)传到任意有限能量向量。用于刻画小圆盘最优态和一般磁通剖面。仍记 $c_e=e/(2\pi)$，$W(f)=e^{iQ(f)}$，$\mathcal E(\psi)=\|H^{1/2}\psi\|^2$。本页的下界也适用于不要求无穷远荷已识别的表示。

## 通量窗的平方分割

对任意固定个实光滑紧支测试 $h_1,\ldots,h_k$，选择复振幅也可由实部、虚部分开处理。$Q_i=Q(h_i)$ 有共同谱测度。取实光滑 $\chi$，支在单位球且 $\int_{\mathbb R^k}\chi^2=1$。令
$$
           M_z=\sigma^{-k/2}
                   \chi\big((Q_1-z_1,\ldots,Q_k-z_k)/\sigma\big)
                        \qquad (\sigma>0).
$$
对任意有限能量向量，有
$$
\begin{aligned}
     \int\|M_z\psi\|^2dz&=\|\psi\|^2,\\
     \int\mathcal E(M_z\psi)dz
       &\le \mathcal E(\psi)
                  +C_\chi e^2\sigma^{-2}\|\psi\|^2
                                     \sum_i\|\nabla h_i\|_2^2 .
\end{aligned}                                                       \tag{1}
$$
第一式由谱定理。第二式先把 $H$ 换成 $(1-e^{-tH})/t$。设 $f_\xi=\sum_i \xi_i h_i$，按酉 Fourier 归一化，向量值 Plancherel 给
$$
      \int (M_z\psi,e^{-tH}M_z\psi)dz
         =\int |\widehat\chi(\xi)|^2
           (\psi,W(f_\xi/\sigma)^*e^{-tH}W(f_\xi/\sigma)\psi)d\xi .
$$
右侧从 $\xi$ 与 $-\xi$ 取平均。由[真实闭性和板的二阶导数界](sector.md#同列完备化)，
$$
   \|W(f)^*e^{-tH}W(f)+W(f)e^{-tH}W(f)^*-2e^{-tH}\|
                              \le C e^2 t\|\nabla f\|_2^2 .
$$
积分再单调取 $t\downarrow0$ 得 (1)。这只用实磁通板在实源上的界，未使用能量本征向量的存在性。

## 任意有限能量向量

设 $h_i$ 在 $L^2(\mathbb R^2)$ 中标准正交。对 $M_z\psi$ 在 $z\ne0$ 时取测试 $\sum_i z_i h_i/|z|$，其时间零读数的谱下端至少为 $|z|-\sigma$。由[磁能下界 (2)](cost.md#对任一时间零测试的下界)，逐个 $z$ 得
$$
       2c_e^2\mathcal E(M_z\psi)
                    \ge (|z|-\sigma)_+^2\|M_z\psi\|^2 .
$$
在 $M_z$ 的谱支撑上，$|Q|\le(|z|-\sigma)_++2\sigma$。平方积分的三角不等式和 (1) 给
$$
 \boxed{\quad
    \left(\sum_i\|Q(h_i)\psi\|^2\right)^{1/2}
       \le \sqrt{2} c_e\left(\mathcal E(\psi)
           +C_\chi e^2\sigma^{-2}\|\psi\|^2
                                  \sum_i\|\nabla h_i\|_2^2\right)^{1/2}
                   +2\sigma\|\psi\|.
       \quad}                                                      \tag{2}
$$
特别 $\operatorname{Dom}(H^{1/2})\subset\operatorname{Dom}(Q(h))$。取单个任意非零 $h$，归一后优化 $\sigma$，得到
$$
      \|Q(h)\psi\|\le \sqrt2 c_e\|h\|_2\mathcal E(\psi)^{1/2}
              +C e(\|h\|_2\|\nabla h\|_2)^{1/2}\|\psi\| .
                                                                    \tag{3}
$$
连续性使它延拓到 $H^1$，由 Weyl 群的强收敛与导数的闭性识别生成元。对二维空间缩放 $h^{[r]}(x)=h(x/r)$，将 (2) 用于 $r^{-1}h_i^{[r]}$，取 $\sigma=r^{-1/2}$，即
$$
   \left(\sum_i\|Q(h_i^{[r]})\psi\|^2\right)^{1/2}
                \le \sqrt2 c_e r\,\mathcal E(\psi)^{1/2}
                                        + C_{h,e}\sqrt r\,\|\psi\| .
                                                                    \tag{4}
$$
常数只对预先固定的那组测试作断言。

格点也有一致版本。写 $T$ 为正一步，$\mathcal E_N(\psi)=\epsilon^{-1}(\psi,(1-T)\psi)$。在 (1) 用[一步共轭双差](sector.md#原格的板范数)，代价为 $C_\chi e^2\sigma^{-2}\sum_i\|D h_{i,\epsilon}\|^2$。但 (2) 的格点版本若直接取一步，谱上限 $1/\epsilon$ 不足以控制无界磁通。对后面的倾斜转移只需**经一步热演化**的界，下面给出它的单窗推导。

## 一步平滑后的格点界

令 $h$ 为任一实格点表，$L=\epsilon\|h\|_2$，$D=\|D_\perp h\|_2$，这里取格点计数范数。若 $L$ 有固定正下界，$L+D$ 有固定上界，则存在常数 $C$ 使
$$
           \|Q_0(h)T\psi\|^2
                     \le C(\mathcal E_N(\psi)+\|\psi\|^2).         \tag{5}
$$
证明中 $Q_0(h)$ 直接按给定表与水平磁通求和，$h$ 不再采样。令 $\sigma=1$ 作单窗格点分割，先作用到 $u=T\psi$。由[压缩谱上界 (3)](cost.md#对任一时间零测试的下界)的 $k=1$，得到
$$
       \int \min((|z|-1)_+^2,1/\epsilon)\|M_z u\|^2dz
                                \le C(\mathcal E_N(\psi)+\|\psi\|^2).
$$
即 $Q_0(h)$ 至 $\epsilon^{-1/2}$ 量级的二阶矩已受控。还须处理更大尾部。为此**先对原 $\psi$** 作同样的谱分割，在 $|Q_0|>c/\sqrt\epsilon$ 的部分 $\psi_>$ 有
$$
          \|\psi_>\|^2\le C_c\epsilon(\mathcal E_N(\psi)+\|\psi\|^2).
$$
由[时间零界 (7)](sector.md#原格的板范数)，$\|Q_0 T\|\le C/\sqrt\epsilon$，此部分即得 (5)。余下 $\psi_<$ 满足 $\|Q_0\psi_<\|^2\le C_c(\mathcal E_N(\psi)+\|\psi\|^2)$。将 $Q_0$ 移到 $T$ 右侧，交换子的范数至多 $C e\sqrt\epsilon D$，由[一步闭性](sector.md#原格的板范数)和一阶板界得到。两者相加证明 (5)。采用光滑近似谱切口或直接用有限格的 Borel 时间零乘子均可。

## 圆盘最优态的刚性

取[圆盘结论](cost.md#结论)的测试和带荷空间，固定 $b\ne0$。对满足相应投影条件的单位向量 $\psi_{r,\delta}$，若
$$
       \lim_{\delta\downarrow0}\limsup_{r\downarrow0}
            2c_e^2 r^2\mathcal E(\psi_{r,\delta})\le b^2/\pi ,
$$
则任意固定实光滑紧支 $f$ 有
$$
    \lim_{\delta\downarrow0}\limsup_{r\downarrow0}
         \left\|\left(Q(f^{[r]})-
               \frac b\pi\int_{|x|<1} f(x)d^2x\right)
                             \psi_{r,\delta}\right\|=0 .             \tag{6}
$$
也可按规定的两列正数理解上下极限。在 (4) 先取 $h_1=h_\delta/\|h_\delta\|_2$，再取 $f$ 正交于 $h_1$ 的部分归一为 $h_2$，若该部分为零就省去。按固定 $\delta$ 送 $r\to0$，第一项范数至少 $(1-\delta)|b|/\|h_\delta\|_2$，其平方再送 $\delta\to0$ 后已达到右侧全部平方预算。故第二项在两重极限下趋零。第一项的读数又在 $b/\|h_\delta\|_2$ 的 $\delta|b|/\|h_\delta\|_2$ 邻域中。分解 $f$ 并令 $h_\delta\to\mathbf1_{|x|<1}$ 于 $L^2$ 即得 (6)。这给各固定缩放窗的二阶矩收敛，未对逐点磁通赋值。
