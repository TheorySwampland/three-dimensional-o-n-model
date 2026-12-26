# 逐层去掉坏点后的磁向量在低频小于一次

**研究推导，待复核。** 使用[分段法向指数](interval.md)的磁场、尺度及任一有限模板族，使用[两套坐标与掩膜](cover.md#两套坐标)。这里的「磁向量」指所测的**空间**向量 $A(x)=\mathcal A(s^\Delta\Phi(x+s\,\cdot))$。其各分量只是实际磁场的局部有界函数。目标是在两个不同样本和两套坐标中同时选择一份掩膜，使两边的全部低频磁向量都小。主要步骤是对每一个尺度，先从好点的法向积分控制热平均，再给坏点加上缓慢变化的截断。不能在最后一次性删去坏点后直接使用原来的法向估计。

## 结论

取
$$
    L=1+\log(1/s),\qquad p=s^{-1}L^{-100},\qquad
    \ell_0\asymp s L^{30},\qquad K=L^2,\qquad G(x)=e^{-|x|^2/2}.
$$
两套坐标分别取一个符合[联合结论](interval.md#位置模板和掩膜)的样本，可用各自的模板族。样本不必独立。则可从[预备的有限族](cover.md#两套坐标)选择一对相容掩膜 $\varphi^{(0)}(x)=\varphi^{(1)}(g(x))$，以各自的坐标及磁向量记 $F=G\varphi A$，两边均有
$$
     \boxed{\quad
       |\widehat F(\xi)|\le C s L^{-19}(1+|\xi|)
                              \quad (|\xi|\le s^{-1/8}).
        \quad}                                                      \tag{1}
$$
常数对每一族内的所有模板一致。若另有预定紧支光滑权 $f$，则
$$
   \left|\int f(x)\varphi(x) A(x)\,dx\right|
                  \le C s L^{-19}\|(1-\Delta_x)^8(f/G)\|_1 .         \tag{2}
$$
这里 $\Delta_x$ 为三维 Laplace 算子。事实上 (1) 的范围内用 $\widehat{f/G}$ 的加权绝对积分即可，范围外由 $\|F\|_1\le C$ 和该权的 Fourier 衰减，余项为 $O(s^{13/8})$ 乘同一范数。若只需一套坐标，第二套可原样重复。

## 两个平方估计

取热核 $P_t=e^{t\Delta_x}$，$P_{\ell^2/2}$ 对应核 $K_\ell$。对 $L^2$ 向量场 $U$ 写
$$
       E_\ell(U)^2=\int_0^{\ell^2}\|P_t U\|_2^2\,dt
              \asymp\int \frac{|\widehat U(\xi)|^2}
                                      {\ell^{-2}+|\xi|^2}\,d\xi .
$$
此处及以下 $\widehat U$ 用核 $e^{\mathrm i\xi\cdot x}$，常数吸收 Fourier 规范。递推时保留热积分本身，因有首项系数为一的
$$
         E_{2\ell}(U)^2\le E_\ell(U)^2+3\ell^2\|K_\ell*U\|_2^2 .      \tag{3}
$$
令 $M_a$ 是有界 Lipschitz 函数 $a$ 的乘法算子。有
$$
           \|[P_t,M_a]U\|_2\le C\,{\rm Lip}(a)\,E_\ell(U),
                                     \qquad 0<t\le\ell^2 .           \tag{4}
$$
确实按 Fourier 乘子可写 $U=\ell^{-1}U_0+\sum_{j=1}^3\partial_j U_j$，$\sum_{j=0}^3\|U_j\|_2^2\le C E_\ell(U)^2$。取 $\ell^{-1},\partial_j$ 对应符号的共轭分别除以 $\ell^{-2}+|\xi|^2$ 即可。交换子核含 $a(y)-a(x)$，第零项的行列绝对积分各由 $C\,{\rm Lip}(a)\sqrt t/\ell$ 控制。其它项在 $y$ 分部积分，导数落在热核或 $a$，两项的行列绝对积分都由 $C\,{\rm Lip}(a)$ 控制。这给出 (4)。

第二个估计用 $\mathcal R_\omega$ 表示法向 $\omega$ 的平面积分，$\nu$ 是球面概率，置
$$
        V_{\ell,z,\omega}(U)
             =\ell\int|\mathcal R_\omega(
                    K_\ell(\cdot-z)\,\omega\cdot U)(t)|^2dt .
$$
则
$$
   \ell^2\int_{\mathbb R^3}\int_{S^2}
                     V_{\ell,z,\omega}(U)\,d\nu(\omega)\,dz
                                      \le C E_\ell(U)^2.            \tag{5}
$$
沿高度作 Fourier，所得正是三维 Fourier 在相应径向直线的限制，再按极坐标积分。因此固定 $z$ 的方向平均至多为
$$
      C\ell\int |\eta|^{-2}
                      |\widehat{K_\ell(\cdot-z)U}(\eta)|^2\,d\eta .
$$
对 $z$ 应用 Plancherel 后，(5) 的左侧至多为 $C\int|\widehat U(\xi)|^2$ 乘以下核再积分，
$$
       \ell^3\int|\eta|^{-2} e^{-\ell^2|\eta-\xi|^2}\,d\eta
                      \le C(\ell^{-2}+|\xi|^2)^{-1}.
$$
缩放成 $\ell=1$ 后，在 $|\eta|\ge|\xi|/2$ 和其补集上分别估计即可。

## 一层递推

由 $\ell=\ell_0$ 起按二倍增加至一。在每层开始时，$\varphi$ 为以前各层的掩膜乘积，起始为一。令 $U=G\varphi A$。对这套坐标，以 $G\varphi_\omega A$ 作[分段化检测](cover.md#对每个法向的分段化)。对两边分别取[总半径覆盖](cover.md#总半径)，把两边新加的全部截断函数共同取最小值，记 $\zeta$。每边都有 $0\le\zeta\le1$，
$$
             {\rm Lip}(\zeta)\le C/(K\ell).
$$
更新后的向量为 $\zeta U$。所有模板共同使用这一次选出的 $\zeta$。

先证
$$
         \|\zeta(K_\ell*U)\|_2^2
            \le \frac{C}{L^2\ell^2} E_\ell(U)^2+C s^2 L^{-50}.      \tag{6}
$$
事实上只需考虑 $z\in Q_R$，$R=100\sqrt L$，外面的积分由 $|U|\le G$ 的高斯尾远小于最后的误差。若 $\zeta(z)>0$，距 $z$ 不超过 $C s^{40}$ 的最近空间网点为好点，因为每个坏点都在半径 $K a$ 的零值球的内部，离边界至少 $a\ge\ell$。好点处至少 $7/8$ 的方向对全部模板都满足 (3) 的反面，式号指[法向积分的检验](interval.md#位置模板和掩膜)。把网点移到 $z$，可以在阈值中再加 $s^{10}$。确实 $m$ 及 $\sqrt V$ 对中心的 Lipschitz 常数都至多 $C/\ell$，对归一高斯求导后用放宽固定倍的高斯即可。

把该方向的 $G\varphi_\omega A$ 换回 $U$。读数的差及两个平方根的差都至多
$$
             C\big(K_\ell*|\varphi_\omega-\varphi|^2(z)\big)^{1/2}.
$$
前者用 Jensen，后者先在每张平面上作 Cauchy，并用 $\ell\mathcal R_\omega K_\ell\le C$。因此在这些方向，
$$
       |\omega\cdot (K_\ell*U)(z)|^2
            \le C L^{-2}V_{\ell,z,\omega}(U)
                     + C s^{20}+ C K_\ell*|\varphi_\omega-\varphi|^2(z).
$$
左侧按这些方向积分至少是 $(1/3-1/8)|(K_\ell*U)(z)|^2$。右侧可放大至全部方向。乘 $\zeta^2$，对 $z$ 积分，用 (5) 和[分段化误差 (5)](cover.md#对每个法向的分段化)，得 (6)。

由 (4) 和 $0\le\zeta\le1$ 有
$$
 \begin{aligned}
          E_\ell(\zeta U)&\le(1+C/K) E_\ell(U),\\
      \|K_\ell*(\zeta U)\|_2
              &\le\|\zeta(K_\ell*U)\|_2
                                      + C(K\ell)^{-1}E_\ell(U).
 \end{aligned}
$$
第二式允许在 (6) 中把截断放到热平均里面，第一式保留旧能量前面的系数。代回 (3)，得
$$
          E_{2\ell}(\zeta U)^2
                \le (1+C/L^2)E_\ell(U)^2+C s^2 L^{-50}.             \tag{7}
$$
起始 $E_{\ell_0}(GA)\le C\ell_0$。一共 $O(L)$ 步，故最终 $F$ 有
$$
                            E_1(F)\le C s L^{30}.                   \tag{8}
$$
两套坐标间没有交换热核。两套递推各在自己的坐标内进行，只需要同一个截断在两边都有小 Lipschitz 常数。

## 宏观频率

最后掩膜仍在预备族内，故可对频率网中每个 $\xi$ 使用[法向估计 (4)](interval.md#位置模板和掩膜)。把 $\varphi_\omega$ 换回 $\varphi$ 的代价，对 $m$ 和 $\sqrt V$ 都是 $O(s L^{-25})$。确实对高斯权 $G$ 先作 Cauchy，$\|G\|_1$ 和每层积分的上确界有限，再用[分段化误差](cover.md#对每个法向的分段化)。平均方向时，仍可由至少 $7/8$ 的好方向从 $\omega\cdot\widehat F$ 恢复整个向量，复向量也可分别看实部和虚部。平面积分的平方沿用 (5) 证明中的极坐标式，得
$$
       |\widehat F(\xi)|\le
              C\sqrt{ps}\,\|e^{\mathrm i\xi\cdot x} F\|_{\dot H^{-1}}
                               +C s L^{-25}+C s^{10}.               \tag{9}
$$
其中齐次范数用 Fourier 权 $|\eta|^{-2}$ 计平方。

取半径 $R$ 内为一、在半径 $2R$ 外为零、梯度至多 $C/R$ 的光滑截断 $\chi_R$。齐次范数中去掉外尾的代价小于 $s^{10}$，因该范数至多 $C(\|\cdot\|_1+\|\cdot\|_2)$ 且 $|F|\le G$。对主体有
$$
    \|\chi_R e^{\mathrm i\xi\cdot x} F\|_{\dot H^{-1}}
                           \le C R(1+|\xi|)E_1(F).
$$
用对偶即可，因为 $\|\chi_R e^{\mathrm i\xi\cdot x} f\|_{H^1}\le C R(1+|\xi|)\|\nabla f\|_2$，其中局部二阶范数由三维 Sobolev 不等式控制。由 $R=100\sqrt L$、$\sqrt{ps}=L^{-50}$ 和 (8)，(9) 给 (1)。$\widehat F$ 有统一 Lipschitz 常数，补足网点间隙只需 $O(s^{40})$。这也证明了 (2)。
