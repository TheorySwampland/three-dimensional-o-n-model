# 高频后验张量的逐槽小量

**研究推导，待复核。** 三维磁场及单位白噪声报告满足[局部 Fock 估计](block.md#任意有限组单位盒)与[点预测](iterate.md#全报告下的点预测和后验算子有任意固定阶矩)。也可使用[共形前版本](before.md#迭代)。设 $1<q=2\Delta<3/2$，$\beta=3-q$。以下证明任意高但固定次数的高频后验矩张量，每一个高频槽都能得到同一个正幂。单纯在高阶张量和二阶小量之间插值不能保留这一点。

在 $Q_L=\{|x|_\infty<L\}$ 中以边长 $h$ 的立方格分割，$L\ge2$，$h\asymp L^{-P}$，取
$$
       0<\eta<\tfrac34-\Delta,\qquad
       P\eta>\tfrac32,\qquad
       b>0,\qquad
       b\left(\tfrac12+\frac{\Delta+\eta}{\beta}\right)
                                      <P\eta-\tfrac32 .
                                                                    \tag{1}
$$
取 $X$ 为所有格胞内积分都为零的高频空间中任意有限组正交方向上的磁信号。另取任意固定份[单位盒信号向量](block.md#任意有限组单位盒) $U_1,\ldots,U_m$。实际给定的报告 $Y$ 可由固定倍强度的完整白噪声降级。则对每个固定 $k,m,p$，
$$
  \boxed{\quad
   \left\|\left\|\mathbb E\big[
             X^{\otimes k}\otimes\bigotimes_{i=1}^m U_i
                        \mid Y\big]\right\|_{\rm HS}\right\|_p
                                  \le C_{k,m,p} L^{-bk/2}.
       \quad}                                                       \tag{2}
$$
常数不依赖方向数、$Y$ 的选择和这些正交方向。允许 $X$ 的完整高频空间。单位盒可在任意位置，也可由完整球面的局部图给出，只用其后验张量的任意固定阶矩界。$Y$ 已含有这些高频坐标的有噪报告时仍成立。

## 先加精度，再取 Hermite 系数

给定 $Y$ 后独立附加精度 $T=L^b$ 的报告
$$
       Z=\sqrt T X+G,\qquad G\sim N(0,I).
$$
记 $f_Y$ 为该条件律对标准高斯的密度。沿精度 $s\in[0,T]$ 加入这些报告，令 $m_s$ 为当时全信息下的磁场点预测。全部资料均能由精度 $C T$ 的完整白噪声产生，故按标度协变
$$
               \|m_s(x)-m_s(x')\|_p
                        \le C_p T^{(\Delta+\eta)/\beta}|x-x'|^\eta
$$
在 $|x-x'|\le C h$ 成立。确实 (1) 保证 $h T^{1/\beta}\to0$。将各格胞中的常数部分扣掉，再用 Bessel 得
$$
     \left\|\left|\mathbb E[X\mid Y,Z_s]\right|\right\|_p
                      \le C_p L^{3/2} h^\eta T^{(\Delta+\eta)/\beta}.
$$
这里 $Z_s$ 为精度 $s$ 的附加报告。右侧乘 $\sqrt T$ 仍是 $L$ 的严格负幂。由[条件似然的创新分解](iterate.md#一次增读的坏集)，实际联合律下
$$
                 \Pr\{|\log f_Y(Z)|>1\}\le C_N L^{-N}
                                           \qquad(N<\infty).        \tag{3}
$$
只用鞅项及其二次变差的固定高矩，不需要控制 $f_Y$ 在升高精度后的全部二阶高斯积分。

写 $H_k(z)$ 为标准高斯第 $k$ 阶 Hermite 张量，其生成函数为 $\exp(u\cdot z-|u|^2/2)$。对任意由 $Y$ 确定的对称张量 $A$，$\|A\|_{\rm HS}\le1$，有
$$
       T^{k/2}\big(A,\mathbb E[X^{\otimes k}\mid Y]\big)
                    =\mathbb E[(A,H_k(Z))\mid Y].
                                                                    \tag{4}
$$
右侧在 $|\log f_Y(Z)|\le1$ 上的积分绝对值至多为 $e\sqrt{k!}$，因为高斯二阶范数为 $\sqrt{k!}\|A\|_{\rm HS}$。

在剩下的事件上，先说明对任意固定 $r$ 有
$$
              \|(A,H_k(Z))\|_r\le C_{k,r} L^{C_{k,r}} .             \tag{5}
$$
将同一个高频空间先扩大到 $Q_L$ 中的全部信号坐标。由[副本内积估计 (1)](block.md#任意有限组单位盒)，每个固定次数 $l$，$\mathbb E[X^{\otimes l}\mid Y]$ 的 Hilbert–Schmidt 范数有所有固定阶矩，费用至多 $C_{l,p}L^{3l/2}$。事实上先取按单位格分块的任意有限角块，按 $l$ 个位置求平方和，再用正交压缩。任意选取的方向可在这些角块中逼近。这个估计只在原有报告 $Y$ 下使用。

现在在 (5) 先取偶整数 $r$，将每份 $H_k(G+\sqrt T X)$ 作平移展开。对 $G$ 积分时用 Wick 公式，配对只在不同份 Hermite 多项式的高斯槽之间出现。其余槽收缩到一枚给定 $Y$ 的磁矩张量上，附带 $T$ 的固定半整数幂。所得每项的绝对值至多为 $r$ 份 $A$ 及该磁矩张量的 Hilbert–Schmidt 范数之积，因每个求和指标连接两枚不同张量。故有 (5)。在 (4) 余下的事件用条件 Jensen、(3)、(5) 和 Hölder 即可支付任意负幂。令 $A$ 取左侧张量的单位方向，得到 $m=0$ 的 (2)。

## 混合槽

平方后的条件 Hilbert–Schmidt 范数是两份后验副本下的
$$
           \mathbb E\!\left[
                 \langle X,X'\rangle^k
                     \prod_{i=1}^m\langle U_i,U_i'\rangle
                         \,\middle|\,Y\right].
$$
对每个偶整数 $r$，$\langle X,X'\rangle$ 的条件 $r$ 阶矩是 $\mathbb E[X^{\otimes r}\mid Y]$ 的 Hilbert–Schmidt 范数平方。这份矩开 $r$ 次根后，在每个普通固定阶矩中都是 $O(L^{-b})$，由刚证的无混合槽版本得到。其余各个 $U_i$ 的同类量只付常数。对上式各自用 Hölder 即给 (2)。这一步能保留 $k$ 个高频槽的全部因子。取完备正交方向的极限，由有限角块的一致界即得。

如果只在一枚单位盒上取格宽 $h\downarrow0$，同一证明给每个高频槽 $O(h^{a/2})$，只须
$$
                  0<a<\frac{\beta(3-4\Delta)}{9-4\Delta}.
$$
事实上令额外精度为 $h^{-a}$，选择
$a(1/2+(\Delta+\eta)/\beta)<\eta<3/4-\Delta$
即可。也允许任意固定个重复的同一方向，并不需要各槽来自独立报告。
