# 两种磁差在高频所需的符号

**条件推导，待复核。** 用[无柱界的热差](difference.md)的剂量和临界单位，再加[零散好柱](dose.md#共同选列)。对磁标签 $A=Z,U$ 分别在[本标签严格变化的分支](slope.md#两种可能)内讨论。真二荷只需热信号非零。各标签记
$$
   C_{Z,t}=G_t,\qquad C_{U,t}=K_t,\qquad
   f_A(r)=C_{A,t_1}(r)-C_{A,t_2}(r),\qquad
   a_Z=D-q,\qquad a_U=D-2y,\qquad D=3-y .
$$
故 $0<a_Z<1$，$-3/2<a_U<0$。令 $\widehat f_A(p)$ 为三维 Fourier 差，$p=|k|>0$，$\rho_{A,t}$ 为质量测度，
$$
        \widehat f_A(p)
          =\int_{[0,\infty)}\frac{d(\rho_{A,t_1}-\rho_{A,t_2})(M)}
                                     {p^2+M^2} .
$$

## 结论

可以共同选列使两种严格分支各自满足以下结论。对任意 $\epsilon>0$，
$$
   \begin{aligned}
       &\limsup_{p\to\infty}p^{3+a_Z+\epsilon}
                                  [-\widehat f_Z(p)]_+=\infty,\\
       &\limsup_{p\to\infty}p^{3+a_U+\epsilon}
                                  [\widehat f_U(p)]_+=\infty.
   \end{aligned}                                                    \tag{1}
$$
所以普通磁标签的差虽在所有正距严格正，却要求任意高频处有**负**读数。真二荷则要求相反的**正**读数。这里没有断言高频最终单号，亦未无条件排除普通磁标签全不变的分支。

真二荷热差是局部 $L^2$ 函数，短距仍在某些环上无界。在[一荷质量谱的两项抵消](difference.md#结论)之外，若普通标签严格变化，还有
$$
    \boxed{\qquad
          \int_{[1,\infty)} M^\alpha
                \,d|\rho_{Z,t_1}-\rho_{Z,t_2}|(M)=\infty
                    \qquad(\alpha>1+D-q).
          \qquad}                                                   \tag{2}
$$
若 $y>4/3$，真二荷标签严格变化也迫使相应有号谱的总变差无穷。

## 标志小盒上的一次斜率

选[共同平移表](onset.md#在平移表中保留温度)时另记录两个物理互离非负光滑磁窗 $h_1,h_2$，支撑间所有距离位于 $[1,2]$，以及一枚与之互离的非负非零光滑紧支 $g\le1$。保留临界处
$$
             \langle A(h_1)\bar A(h_2)D_0(g)\rangle .
$$
$D_0$ 是临界中心化温度标量，这里用每个标志自己的单位，记录方式如[流的临界斜率](ultraviolet.md#正频率的短窗斜率)。标志处由[严格次高斯矩](dose.md#结论)有共同界。若标签有严格变化，该值严格正。以适当小的正有理门槛作事件，按条件遍历均值，根处可要求此事件沿负方向有正频率，且同时有标志。

取此串 $s=2^j\downarrow0$，在 $sR$ 的单位下，齐次剂量分别为 $t_iD_j$，$D_j=\lim_R\Gamma_{sR}/\Gamma_R=s^{D+o(1)}$。由[标志的共同小剂量连续模](probe.md#用可用小盒读大剂量)和局部倾斜的任意固定阶矩界，斜率在该起点仍有共同正下界，局部改温的二阶余项一致受控。于是只从 $t_1D_j$ 在 $g$ 上再升温 $(t_2-t_1)D_j$，以 Ginibre 对比全格，得到
$$
             \int_{1\le |x|\le2} f_A(s|x|)\,dx
                           \ \ge\ s^{a_A+o(1)} .                   \tag{3}
$$
换元因子是 $C_{A,0}(s)$，即 $s^{-q+o(1)}$ 或 $s^{-2y+o(1)}$。窗的卷积有界，差核非负，故可以舍去窗权。两种标签用到的短距列允许不同。这里用局部斜率返回，不需要逐个平移后的场有相同的全空间剂量导数。

## 高斯平滑的两种读法

置
$$
      B_A(s)=\int_{\mathbb R^3}
                  \frac{e^{-|x|^2/(4s^2)}}{(4\pi s^2)^{3/2}}
                                     f_A(|x|)\,dx
             =\int_{\mathbb R^3} e^{-s^2|k|^2}
                            \widehat f_A(|k|)\,\frac{dk}{(2\pi)^3}.
$$
在 (3) 的各自子列，$B_A(s)\ge s^{a_A+o(1)}$。对真二荷，这个下界趋于无穷。若 (1) 第二行失败，可减小 $\epsilon$ 使 $a_U+\epsilon<0$，高频用正部上界，单位球内用两张原正谱，得到
$$
                       B_U(s)\lesssim 1+s^{a_U+\epsilon},
$$
矛盾。若 $y>4/3$，则 $a_U<-1$。有号质量谱的总变差有限将使 $f_U(r)=O(1/r)$，直接违反 (3)。

对一荷，由[碰撞处消失 (1)](difference.md#结论)知 $B_Z(s)\to0$。反设 (1) 第一行失败，可取 $a_Z+\epsilon<2$。若 $0<u<s$，由于 Fourier 侧权差有固定符号，
$$
 \begin{aligned}
       B_Z(s)-B_Z(u)
           &\le \int (1-e^{-s^2|k|^2})[-\widehat f_Z(|k|)]_+
                                             \,\frac{dk}{(2\pi)^3}\\
           &\lesssim s^2+s^{a_Z+\epsilon}.
 \end{aligned}
$$
送 $u\to0$ 得矛盾。这个论证未假定有号 Fourier 差可积。

最后若 (2) 失败，减小 $\alpha$ 使 $1+D-q<\alpha<2$。由 (3) 的[一荷 Abel 估计](difference.md#结论)，有号质量和及一阶矩均为零。于是
$$
      4\pi r |f_Z(r)|
         \le\int |e^{-rM}-1+rM|\,d|\rho_{Z,t_1}-\rho_{Z,t_2}|(M)
         \lesssim r^\alpha ,
$$
再与本页 (3) 矛盾。
