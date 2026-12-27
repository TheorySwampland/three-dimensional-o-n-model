# 四分量弱桥的锥壳中偏差率

**研究推导，待复核。** 取[四分量弱桥](../frame/lamp.md#结论)的三维最近邻零场球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂 $1+\delta>1$、旧路后有效尺度及合格初表 $q$。使用[真二荷混色矩](../fock/palette.md#结论)。保持[实际正态涨落](normal.md#结论)的联合聚点、真实终点 $B$、弱桥时间 $\ell=L(v_B)$、各圈时间 $x_\gamma=L_\gamma(v_B)$、壳数 $n$、非负光滑终点权 $\chi$ 及其质量 $m$。要求 $m$ 有统一正底，记 $\mathbf P$ 为以 $\chi(B)/m$ 加权的概率，$\mathbf E$ 为相应期望。

## 结论

用[参考方差](variance.md#结论)的 $V_n$ 和 $v$。在 $t>0$ 充分小且 $\epsilon=\pm1$ 时，
$$
 \boxed{\quad
        \log \mathbf E e^{\epsilon t(\ell-n)}
                 =\tfrac12 V_n t^2+O(t+n t^{7/3}).
       \quad}                                                       \tag{1}
$$
若 $V_n\gtrsim n$，例如全部试验壳采用的方向夹角均至多 $\pi/3$，则任取 $d_n/\sqrt n\to\infty$，$d_n/n\to0$，
$$
 \boxed{\qquad
       \log\mathbf P\{\epsilon(\ell-n)\ge d_n\}
              =-(1+o(1))\,\frac{d_n^2}{2 V_n}.
       \qquad}                                                      \tag{2}
$$
这里固定 $n$ 先取格距极限，再令 $n$ 增大。

## 不触碰磁腿的三色试验

写 $A=\sqrt v\, U\sqrt v$，$U=G/\sqrt2$，$\omega=e^{2\pi\mathrm i/3}$。取
$$
       D_*=\operatorname{diag}(0,1,\omega,\bar\omega),\qquad
       w_*(x)=\tfrac14\operatorname{tr}e^{xD_*}
                    =1+\tfrac34\sum_{j\ge1} x^{3j}/(3j)! .
$$
第一色不承受势，因而即便尚未识别弱桥时间的分布，也有
$$
      \mathbf E\prod_\gamma w_*(u x_\gamma)
            =\exp\left(\sum_{j\ge1}
                        \frac{u^{3j}}{2j}\operatorname{tr} A^{3j}\right)
                 \le e^{C n u^3}\qquad (0\le u\le c).
                                                                    \tag{3}
$$
说明其逐阶传递。在[物理矩 (1)](../overlap/total.md#物理矩)取 $D_*$。只要弱桥上有一枚标记，贡献就为零。在圈上有 $k\ge1$ 枚标记时，无色圈权为 $\operatorname{tr}(D_*^k)/4=3\mathbf1_{\{3\mid k\}}/4$。所以[等高 (2)–(3)](../fock/height.md#非负标记表)中取 $r_0=3$，实际系数保留 $3/4$ 的逐块因子，全部为正测度。这给真实终点与时间的联合传递。按[单区公式](../fock/unity.md#先还原终点再代势)在互异高度代入分离 Wick 矩，以终点为心平移势，真空积分不依赖终点，乘上 $m$ 后按概率归一即消去。循环长 $3j$ 的色迹是三，计数除数 $6j$，给 (3)。由[壳算子](../frame/ring.md#壳算子)，$\|A\|\lesssim1$，$\operatorname{tr} A^3\lesssim n$，所以正系数求和及上界成立。全程只在联合聚点中取矩母式。

## 两侧共用一份圈权

令 $X=\epsilon(\ell-n)$，
$$
         w_4(x)=(\cosh x+\cos x)/2,\qquad
         W(z)=\prod_\gamma w_4(z x_\gamma).
$$
在足够小的 $z>0$ 上有
$$
           \log\mathbf E[e^{z X} W(z)]
                    =\tfrac12 V_n z^2+O(z+n z^3).                  \tag{4}
$$
确实由[四次单位根公式](../frame/lamp.md#为负实剂量保留全部闭圈)，左边为 $\log[R_H(\epsilon z)/m]-\epsilon z n$ 再加一个 $O(nz^4)$ 的真空指数，故可用[参考开链 (1)](variance.md#结论)。因 $W(z)\ge1$，(4) 立刻给 (1) 的上界。

在正半轴上
$$
        \log w_4(x)\asymp\min(x^4,x),\qquad
        \log w_*(x)\asymp\min(x^3,x).
$$
这由零点展开、无穷远主指数及中间紧区的严格正性得到。因而存在固定 $C$，使对所有 $p\ge1$ 和 $x\ge0$ 都有 $w_4(x)^p\le w_*(C p x)$。用 (3) 得
$$
                \log\mathbf E W(z)^p\le C' n p^3 z^3
                                     \quad(C p z\le c).
$$
取 $p=t^{-1/3}$，$p'=p/(p-1)$，$z=t/p'$。由 Hölder，
$$
         \log\mathbf E e^{t X}
           \ge p'\log\mathbf E[e^{zX}W(z)]
                         -(p'/p)\log\mathbf E W(z)^p .
$$
首项由 (4) 为 $V_n t^2/(2p')+O(t+n t^3)$，后项至多 $O(n t^{7/3})$，得到 (1)。

## 倾斜到目标时间附近

令 $d=d_n$，$V=V_n$。以 $t=d/V$ 代入 (1) 后用指数上界得到 (2) 的上界。反向时固定 $0<\delta<1/2$，按 $e^{t X}$ 归一倾斜，取 $t=(1+\delta)d/V$。在该律中令 $a=\delta d/V$，则
$$
      \log\mathbf E_t e^{\pm a (X-Vt)}
              =\tfrac12 V a^2+o(d^2/V).
$$
这是 (1) 对 $t,t\pm a$ 的直接差，因 $d\gg \sqrt n$ 且 $d=o(n)$。于是 $d\le X\le (1+2\delta)d$ 在倾斜律下概率趋一。换回原律，得
$$
      \log\mathbf P\{X\ge d\}
             \ge \tfrac12 Vt^2-t(1+2\delta)d+o(d^2/V).
$$
令 $\delta\downarrow0$ 即得 (2)。
