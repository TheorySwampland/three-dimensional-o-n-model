# 同向源态在任一真球帽上的相对模二次矩

**研究推导，待复核。** 取三维最近邻自由 XY 任一伸缩不动磁聚点的[三球面同向源态](../hitting/hemisphere.md) $\xi=\xi_T$，$T$ 固定实数。使用柱时间的单位球面 $S^2$，完整物理网或磁网均可。$\Omega$ 为真空，$D$ 为径向能量。真球帽指半径 $0<r<\pi$，记相应的盘代数为 $M$。在 $M$ 上以 $\omega,\varphi$ 分别记 $\Omega,\xi$ 的态，对易子上加撇。沿用[相对 Tomita 约定](../hitting/araki.md)及[空间导数的支撑](../selection/first.md#在一份正形式中扣去四个模对数)。写
$$
            L_M=\log\Delta(\omega/\varphi')
$$
为相对模对数，在 $\overline{M\xi}$ 上读取，虚幂在核上取零。

## 结论

有
$$
 \boxed{\qquad
              \|L_M\xi\|\le C_{T,r},\qquad
          R_M(\xi)=D_M(\xi\Vert\Omega)<\infty .
               \qquad}                                               \tag{1}
$$
右端在 $r$ 的紧子区间及所有球心上共同。只用已知的 $D\xi$ 有限，不要求此向量的高阶图界。另有 $\psi_k=Y_k\Omega,\ Y_k\in M'$，使
$$
          \boxed{\quad
                \|Y_k\|\le e^{C k},\qquad
                  \|\psi_k-\xi\|\le C_{T,r}/k ,
                               \qquad k\ge1 .
                \quad}                                               \tag{2}
$$
与[任一低带的盘外制备](../membrane/cycle.md)不同，这里直接针对整份同向源态，允许随 $T$ 改变逼近误差的常数。

## 半球

先取开半球 $N$。按[赤道乘子及截断 (5)、(6)](../hitting/hemisphere.md#有界扰动再取极限)，$B_j$ 为截到 $[-j,j]$ 的半球加权磁迹，$\xi_j$ 为 $T B_j$ 的归一化 Araki 向量，$Z_j$ 为相应配分比。$\xi_j\to\xi$，两者均为 $N$ 的循环分离向量。由[改变右向量 (4)](../hitting/araki.md#换右向量)，
$$
      \log\Delta_{\Omega|\xi_j}\,\xi_j
                           =(\log Z_j-TB_j)\xi_j .
$$
右边一致有界。确实 $Z_j\to e^{F(T)}$，而
$\|B_j\xi_j\|^2$ 由整圈有界扰动的欧氏积分给出，插入是 $B_j^2$。用 Cauchy、球迹四次矩和扰动指数的二阶上盖即可，后一项由角度 Jensen 及单层指数矩控制。若 $T\ge1$，还可将所需上盖取成关于 $T$ 的多项式，见下节。

相对 Tomita 图投影强收敛。确实原图的核心
$(X\xi_j,X^*\Omega)$ 与伴随图的核心 $(Y\Omega,Y^*\xi_j)$ 分别收敛到目标两图的相应核心，$X\in N,\ Y\in N'$。第二槽按反线性取共轭，交换槽并改变一处符号后两图正交互补。故 $(1+\Delta_{\Omega|\xi_j})^{-1}$ 强收敛。将 $\log^2 x$ 以任意常数截顶，用连续函数演算后放开截顶，即得
$$
                    \|L_N\xi\|<\infty .
$$
还可直接取未截断的上界
$$
                  \|L_N\xi\|\le\|(F(T)-TB)\xi\| ,
$$
因截幅的整圈公式在有额外 $B_j^2$ 时仍由共同高矩收敛，$B$ 为完整加权磁迹。真空或同向源保持球面旋转，故所有半球有同一上界。

## 改变半径与取补

若 $M\subset N$，$\xi$ 对 $M$ 分离。把相对 Tomita 图取在 $\overline{M\xi}$ 上，变分公式给
$$
 \begin{aligned}
       \langle\xi,(s+\Delta(\omega/\varphi'))^{-1}\xi\rangle
          &=\sup_{X\in M}
               \left[2\Re\langle \xi,X\xi\rangle-
                      s\|X\xi\|^2-\|X^*\Omega\|^2\right] \\
          &\le \langle\xi,(s+\Delta_{\Omega|\xi,N})^{-1}\xi\rangle
                                      \qquad(s>0).
 \end{aligned}
$$
首式是图范数中的平方配方，分离性保证在核心上没有删去 $X^*\Omega$ 的支撑。这已足够控制负对数。用
$$
      \int_0^1\frac{\log(1/s)}{s+x}\,ds
                 \asymp \log^2(1/x)\quad(0<x<1/2)
$$
及该积分在 $x\ge1/2$ 时有界，便得到负部的二次矩。正部用 $\log_+^2 x\le C x$ 及相对模的一次矩至多一。于是所有至多半球的帽都有共同上界。

对更大球帽改用 $M'$，它是更小的对跖球帽。按[余循环的向量式](../selection/first.md#在一份正形式中扣去四个模对数)有
$$
       \Delta(\omega/\varphi')^{it}\xi
                 =\Delta_{M,\Omega}^{it}\Delta(\omega'/\varphi)^{it}\xi .
$$
虚幂在相应零空间上取零，$t=0$ 时两份相对模的支撑均保持 $\xi$。由[同向源的能量导数](../hitting/hemisphere.md#整份能量)有 $\xi\in\operatorname{Dom}D$，故盘模绝对二阶矩有限。右端两酉作用在 $\xi$ 上的差商均收敛，乘积的导数也存在。于是
$$
       \|L_M\xi\|\le \|L_{M'}\xi\|+
                        C(\sin r)^{-1}\|(1+D)\xi\|.
$$
用的是[球壳的盘模公式](polar.md#一个球壳的全部方向)和 $a+a^{-1}=2/\sin r$。

特别可以取
$$
                  1+\|L_M\xi\|\le C\,\frac{1+T^2}{\sin r} .        \tag{3}
$$
确实记整球同向源未乘 $T$ 为 $W$。$B,W$ 及[柱时间导数](../hitting/hemisphere.md#整份能量)中的线性插入
$\int_{-\infty}^0a'(v)Y_v\,dv-Y_0$ 都是固定磁窗或球迹。它们各自及按赤道反射后的读数均有次高斯界，由二阶有限及[磁矩的 Wick 上盖](../copy/magnet.md#正径向隙是普通磁矩)即可，带符号窗先取绝对权。故 $0\le F(T)\le C T^2$。对上述任一读数 $Z$，在整球倾斜律下，
$$
             \Pr_T(|Z|>u)\le \min(1,C e^{C T^2-c u^2})
$$
由 Cauchy 和配分比下界一得到。因此 $\mathbb E_T|Z|^2\le C(1+T^2)$。对 $D\xi$ 的范数平方在球反射中用两次线性插入并以 Cauchy 上盖，再乘 $T^2$，得到 (3)。常数允许依赖固定场。

## 以对易子作准备

只需在包含目标球帽且不小于半球的一份盘上证明 (2)，故设 $\xi$ 对 $M$ 循环。此时 $\varphi'$ 忠实，$\Delta=\Delta(\omega/\varphi')$ 无核。下面说明
$$
        \Delta^{1/2}\xi=Y_0\Omega,\qquad
                             Y_0\in M',\quad\|Y_0\|\le1 .
$$
令 $\xi_+$ 是 $\varphi$ 的自然锥代表，$e=s_M(\varphi)$。按标准形式的相对 Tomita 极分解，
$\Delta_{\Omega|\xi_+}^{1/2}\xi_+=J_\Omega e\Omega$。这里相对 Tomita 映射在核心 $X\xi_+$ 上取 $e X^*\Omega$，相对模共轭为 $J_\Omega$ 在初支撑上的限制。将 $X\xi_+$ 送到 $X\xi$ 给出 $M'$ 中的部分等距 $V$，正好搬动两张相对 Tomita 图的输入，故
$Y_0=V J_\Omega e J_\Omega$ 即可。

另由[空间导数及余循环](../selection/first.md#在一份正形式中扣去四个模对数)，$\Delta^{it}\Delta_{M,\Omega}^{-it}$ 属于 $M'$ 且为酉。两份分子相同，故两群在 $M$ 上实现相同的模自同构。这说明
$$
        \Delta^{it}\Delta^{1/2}\xi
                    =Y(t)\Omega,\qquad
                             Y(t)\in M',\quad\|Y(t)\|\le1 ,
$$
其中 $Y(t)$ 为上述余循环乘 $Y_0$ 的真空模共轭移动，强连续。

取固定光滑函数 $f$ 支于 $[-1,1]$，在 $[-1/2,1/2]$ 等于一。令 $g_k(x)=e^{-x/2}f(x/k)$。按 Fourier 反演，
$$
     \psi_k=f(L_M/k)\xi=g_k(L_M)\Delta^{1/2}\xi
               =\int \widehat g_k(t)Y(t)\Omega\,dt .
$$
两次分部积分得 $\|\widehat g_k\|_1\le C k e^{k/2}$，而 $\|\psi_k-\xi\|\le C k^{-1}\|L_M\xi\|$。这证明 (2)。若目标小于半球，直接用同心半球的制备。

还可同时对球面时间的平滑向量
$$
      \xi_\delta=\int f_\delta(u)e^{iuD}\xi\,du
$$
使用 (2)，这里 $f_\delta$ 是支于 $(-\delta,\delta)$ 的任一光滑概率核。确实先对稍大真球帽取 $Y_k$，用同一核平均其真实时间共轭。由[球柱局部几何](../fixed/group.md#表示与局部几何)，只要 $\delta$ 小于所留余量，所有共轭仍同目标盘对易。因此制备误差和算子范数不变，且 $\xi_\delta\to\xi$ 于 $D$ 的一阶图中。球面转动及磁投影同 $D$ 交换，故两者的约化也保留。
