# 一侧真实记录和另一侧任意信道的联合后验

**研究推导，待复核。** 用[两侧合点](germ.md#结论)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点、原温度周期热力学极限、W 与宽二荷纪录。下面不对真实记录一侧计算似然。另一侧只在一张隔开的真面上计算似然，允许原始记录本身是奇异的。

## 给出一侧的全部资料

取
$$
 \mathcal B=\sigma(s_i:x_i\ge dR,\ y_i\le MR),\qquad
 \mathcal A=\sigma(s_i:x_i\le -2dR).
$$
给出 $\mathcal B$，再在 $\mathcal A$ 上按任意预定信道作观测 $Y$，辅助随机数独立于自旋。以 $\xi$ 记 $x=-dR$ 真面的全部自旋，$\pi$ 为其边缘。设在某个概率参考 $\gamma$ 下
$$
         l(\xi,y)=\frac{d\mathcal L(Y\mid \xi)}{d\gamma}(y),
        \qquad \|l\|_{L^a(\pi\otimes\gamma)}\le C,
                      \qquad a>1 .                                \tag{1}
$$
参考、信道均可随格距变。对任何 $\mathcal F\subseteq\sigma(\mathcal B,Y)$，实对称无迹 $T$ 取 $W_R(h)=X_{[Rhu]}^\top T X_{-[Rhu]}$。令
$E_R(h)=W_R(h)-2\sqrt2D_T(0)$。则
$$
      \boxed{\quad
        \limsup_R\ \mathbb E|\mathbb E[E_R(h)\mid\mathcal F]|
                                    \le C' h^2 .
         \quad}                                                     \tag{2}
$$
特别可读 $\mathcal B$ 内任意分块的全部真实振幅。其上的阈值、采样位置或追加报告可依赖 $Y$。还可取 $T=I$ 并将 $E_R$ 换成[扣除内部配对的两份读数之差 (2)](germ.md#结论)，右侧改为 $C'(h^2+{h'}^2)$。这些结论均为先取格距极限，后取合点极限。

实际控制稍强。对 $\mathcal B$ 的边缘 $\mu_{\mathcal B}$，可取任意 $1<q<a$，则
$$
       \limsup_R\
       \left\|\frac{d\mathbb E[E_R(h)\,\mathbf1_{\{(\mathcal B,Y)\in\cdot\}}]}
                   {d(\mu_{\mathcal B}\otimes\gamma)}\right\|_{L^q}
                       \le C_q h^2 .                              \tag{3}
$$
用 $\mathcal B$ 兼指生成它的自旋表。确实给定 $\xi$，$\mathcal A$ 与其余读数及合点附近的自旋条件独立。任取乘积参考下 $q'=q/(q-1)$ 阶范数至多一的测试 $H$，配对正是
$$
        \int \mathbb E[l(\xi,y) E_R(h) H(\mathcal B,y)]\,d\gamma(y).
$$
逐 $y$ 用[两侧合点 (1)](germ.md#结论)，端点矩阶取 $a,q'$，再用 Hölder。这里用的是原格距上先取测试上确界的界，积分不与上极限交换。得 (3)。有号测度的全变差给 (2)。若只用 $\mathcal B$，可令 $l=1$，此时 (3) 本身就是所有固定有限阶的后验界。

## 磁报告和真实外场

一种满足 (1) 的例子是固定有界宏观盒中，逐点以 $2/(R^3g_R)$ 为单位作任意固定总精度的磁报告，全部实轴均可使用。由[一张真面下的匹配似然幂 (1)](../harmonic/renyi.md#结论)，取同协方差高斯输入作参考即有 (1)。若希望磁测量也能先看 $\mathcal B$ 再选择，可先给出盒内全体磁点相同精度的独立高斯报告，再按给定方案逐步降级。当前剩余报告记为
$Z=S U+\xi_0$，其中 $\xi_0$ 在给定自旋及历史时为独立标准高斯。下一条欲用矩阵 $L$，选 $S'$ 满足
$S'^\top S'=S^\top S-L^\top L$。因列 Gram 相同，可将 $Z$ 补独立标准噪声后正交变换成 $LU+\xi_1,\ S'U+\xi_2$，两份噪声独立。只公开第一份，保留第二份递推。初始 $S=\sqrt t\,I$，总精度不超过 $tI$，故全程可用 (2)。

另一个用法是按任意非负 $\mathcal A$ 可测权 $w$ 改变原图，$\mathbb E w=1$。若
$$
                     \|\mathbb E[w\mid\xi]\|_a\le C ,
$$
则按改权后的原图给出 $\mathcal B$，(2) 仍成立，且 (3) 中取参考 $\mu_{\mathcal B}$ 即可。确实只须在积分公式中删去 $y$ 并换入给定 $\xi$ 的均权。这一条件比原权的高矩弱。例如任意有限支撑的实磁场 $h_i$，支在 $\mathcal A$，令
$$
      w=\frac{\exp(\sum_i h_i\cdot s_i)}
                    {\mathbb E\exp(\sum_i h_i\cdot s_i)},\qquad
      \sum_{i,j}|h_i||h_j|\,\mathbb E[s_i\cdot s_j]\le C .
$$
则原权的全部固定阶矩有界，由 Jensen 给分母下界，再逐轴 Hölder，按[单轴高斯矩上界](../../phase-diagram/charge.md)用非负绝对值窗支配即可。这里并未要求磁场在各位置同向。更一般的场只需验证上述隔面条件。

假如将两侧都换成全体真实自旋，尚未给出 (1)。对任意强度的真实振幅报告，(2) 允许将它们全部放在 $\mathcal B$ 内，不能据此在另一侧也无代价给出同样一批资料。
