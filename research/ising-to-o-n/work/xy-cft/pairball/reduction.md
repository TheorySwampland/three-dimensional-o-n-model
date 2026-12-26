# 三维初级的扭率相位与垂直后裔

**条件定理，研究推导待复核。** 采用[三维初级的归一化](packet.md)和[两权共同余量](period.md#两个统一余量)。以下在 $B=0$ 分支取 $1<\tau<q=2\Delta$，所有非真空单态三维初级有 $d-j\ge\tau$。令
$$
          \mathcal S(D,L)=
                  \{D\le d<2D,\ L\le d-j<2L\},
            \qquad 1\le L\le D
$$
其中 $D,L$ 是二幂，则
$$
 \boxed{\quad
   \sum_{\mathcal S(D,L)} b_{d,j}^2
             \sin^2\!\big(\pi((d-j)/2-\Delta)\big)
       \ \lesssim\ D^q L^{q-3/2}
                \min\{1,L^2(L/D)^\tau\}.
       \quad}                                                       \tag{1}
$$
其中不带正弦的和有右侧去掉最小值后的界。后者用[全部自旋的单位窗 (1)](belt.md#两条光锥坐标给全部自旋的初级谱界)，每个 $j$ 有 $O(L)$ 个窗，至多 $O(D)$ 个 $j$ 且 $2j+1\lesssim D$。

## 降维公式的归一化

这里引用 [Hogervorst 的公式 (2.35)](https://arxiv.org/pdf/1604.08913#page=8) 在三维的情形。原文将一般维数的闭式列为猜想，三维证明见 [Song 的式 (15)–(16) 和附录 D](https://arxiv.org/pdf/2311.05375#page=3)。以下把平面两权的符号、二幂和交换重数直接写出，避免在取估计时用错幂次。

给定三维初级 $d,j$，置 $a=(d+j)/2,\ b=(d-j)/2$。允许 $m=0,\ldots,j$ 和 $n\ge0$，则在
$$
                    h=a-m+n,\qquad k=b+m+n
$$
处，[平面最低权的平方](plane.md#只对两条磁腿用反演) $\lambda_{h k}$ 收到这一家族的贡献
$$
 \begin{split}
     b_{d,j}^2 Z_{jm}\, R_n,\qquad
     Z_{jm}=\frac{(1/2)_m(1/2)_{j-m}}{m!\,(j-m)!},\\
     R_n=
       \frac{(1/2)_n}{n!}\,
       \frac{(d-1)_n}{(d-1/2)_n}\,
       \frac{(a)_n(b-1/2)_n}{(a+1/2)_n(b)_n}\,
       \frac{(a-m)_n(b+m)_n}
                         {(a-m-1/2)_n(b+m-1/2)_n} .
 \end{split}                                                        \tag{2}
$$
同一 $(h,k)$ 上各家族相加。具体地，二维块的一份有序项在 $z,w$ 交比的零点首项为 $z^h w^k$，取反向次序即 $m\mapsto j-m$。在径向变量中该首项付 $4^{d+2n}$，相对于原来三维块的 $4^d$ 恰消去公式中的 $16^{-n}$。零层系数由
$$
             P_j(\cos\theta)=
                    \sum_{m=0}^j Z_{jm}e^{i(j-2m)\theta}
$$
直接确定，可展开 Legendre 生成函数的两个平方根。故中间项 $m=j/2$ 只计一次。再将原式中 $(d-1)_{2n}/(d-1+n)_n$ 化成 $(d-1)_n$ 得 (2)。

上述标量外腿的块公式适用，因为[三维家族](helicity.md#一个平面初级可能来自哪里)对两腿空间完整正交分解。每家族的初级系数只由磁腿相对位置确定，平移后裔的配对由将升算子移过来唯一确定，范数由升降交换关系决定，故是同一三维标量外腿块。平面上的相应陈述见[两方向升带](plane.md#变成指数和)。也可只比较零点的形式展开，按平面首项逐带消去后裔即可，不用假设包含应力的块展开。

## 量级与相位

在 $m\le j/2$ 时有
$$
       R_n\asymp_\tau
      \frac1{\sqrt{1+n}}\sqrt{\frac{d}{d+n}}\,
            \sqrt{\frac{b(b+m+n)}{(b+n)(b+m)}} .                     \tag{3}
$$
确实对 $x$ 有固定正下界时，$(x)_n/(x+1/2)_n\asymp\sqrt{x/(x+n)}$，由两个 Gamma 比给出。因 $a-m\asymp a\asymp d$，(2) 中相应两项合用是常数量级。所有减半的参数保持正下界，用了 $d-j\ge\tau>1$。$m\ge j/2$ 时换成 $j-m$ 即可。

只需证 $D\ge16 L$ 的 (1)，其余由无正弦上界得出。对每个三维家族保留 $0\le m,n\le \lfloor L/8\rfloor$。此时 $h\asymp D,\ k\asymp L$，并且
$$
     Z_{jm}\asymp D^{-1/2}(1+m)^{-1/2},\qquad
                        R_n\asymp_\tau(1+n)^{-1/2}.
$$
故这一家族对所选平面块的 $\sum\lambda_{h k}\sqrt{hk}$ 贡献至少
$$
              c_\tau b_{d,j}^2 D^{-1/2}
                             \sqrt L\sqrt L\sqrt{DL}
                         =c_\tau b_{d,j}^2 L^{3/2} .
$$
两份 $\sqrt L$ 分别来自三维自旋向平面转动频率的分解及垂直方向的升带。$k-b$ 为整数，故乘 $\sin^2\pi(k-\Delta)$ 后同一下界只多一个 $\sin^2\pi(b-\Delta)$。所有贡献非负，在有限个可比平面二幂块上用[交叉正积分 (2)](../pairsector/phase.md#交叉正积分)即得
$$
    L^{3/2}\sum_{\mathcal S(D,L)} b_{d,j}^2\sin^2\pi(b-\Delta)
                         \lesssim (DL)^q L^2(L/D)^\tau .
$$
配合无正弦界，证毕。
