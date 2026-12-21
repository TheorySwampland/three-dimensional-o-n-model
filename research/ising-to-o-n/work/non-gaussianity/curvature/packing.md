# 一份报告中同时出现大量局部正曲率

取[整盒分离](separation.md)的三维临界自由 XY、宏观固定有内点的总盒、单尺度增长及
$$
     H\le R,\qquad H\to\infty,\qquad
                         \log\Gamma_R=o(\log H).
$$
不要求高斯极限。可在总盒内预先选择 $m=H^{2-o(1)}$ 个互不相交的局部长方体壳 $D_j$，以及一个确定的 $H^{1-o(1)}\le s_*\le H$。在整个总盒只生成一份标准化报告，原始精度为 $b=s_*/X_R$。记 $p_j$ 为第 $j$ 个局部壳报告的**边缘密度**，$Y_j$ 为这份报告在该壳上的限制。则
$$
 \boxed{\qquad
      \Pr\left\{\#\left\{j:
            \lambda_{\max}(D^2\log p_j(Y_j))\ge1-o(1)\right\}
                            \ge H^{2-o(1)}\right\}\longrightarrow1 .
         \qquad}                                                    \tag{1}
$$
每个被计入的局部试验都只读自己的 $Y_j$，即原始自旋在这一壳上给定本壳记录后的协方差算子范数至少 $(2-o(1))/b$。若条件中还给出其它壳的记录，协方差会变，因此 (1) 不能表述为整个联合密度的 Hessian 有同样数目的正特征值。

## 用较小半径的归一化

按[较小盒子的半径](separation.md#较小盒子的半径)取 $T,\ell,H_0$。特别是
$$
        \log\Gamma_R=o(\log T),\qquad \log T=o(\log H),\qquad
        H_0=H X_\ell/X_R=T^{1+o(1)},\qquad
        m\asymp(R/\ell)^3=H^{2-o(1)} .
$$
在半径 $\ell$ 上有指数 $1/2$ 的向内增长，因此所用正时间磁窗的整面预测范数有一致正下界。较强的增长常数满足
$$
        K=\max_{j\le\ell}\frac{X_j}{X_\ell}(\ell/j)^{3/2}
                \lesssim A_R^2=T^{o(1)} .
$$
最后一步由[反射下界 (2)](../../os/reflection.md#核心尺度关系)
及 $\sum_{j\le\ell}jG(je_1)\lesssim A_R\sqrt\ell$。以下说明[切向分带 (2)](tangent.md)用于 $H_0$ 时，这个非常数的 $K$ 只需付 $T^{o(1)}$。

先固定 $0<\alpha<2/3$，$v=H_0^{-\alpha}$。按[选取连续壳段](strip.md#取条件预测变化较少的一段)选一个厚度 $\asymp v\ell$ 的壳和有界读数 $V$。它对原始精度 $H_0/X_\ell$ 的恢复方差至多
$C v^{-1}(\Gamma_\ell/H_0)^{4/3}$。该构造不需指数 $3/2$ 的向内增长，只在保证预测范数正下界时用了前述指数 $1/2$。

在低端使用[薄区张量界 (3)](depth.md)。该文的宏观核幂次包络多出常数因子 $C K$。具体地，在有一根窗端、$n$ 枚报告标签的平方张量中，完整匹配总共恰有 $n+1$ 条边，两条窗端边也算。因此将该文 (3) 的常数 $C^n$ 放大至 $C^n K^{n+1}$ 就够。组合与几何部分没有额外的 $K$。取低端
$$
                  a=c/(K^3 v\log^{1/3}(3/v)),
$$
Hermite 几何级数仍给趋零的单窗预测，从而 $V$ 的低端剩余方差有正下界。

在[切向分带](tangent.md#在长方向上分带)中，带宽取 $c/(K H_0\sqrt v)$，足以保持行列式谱隙。一次迹和平方迹分别再付 $K,K^2$，带数及逆幂参数也只多出一个 $K$。$K H_0\sqrt v\ll\ell$，故格点取整可用。于是该文 (1) 的费用至多为
$$
              C K^4\big(H_0^{5/2}v^{7/4}
                             +H_0^2 v\log(2\ell)\big).
$$
因 $\log\Gamma_R=o(\log T)$，全部新增因子仅为 $T^{o(1)}$。对
$1<\kappa<(4/3-\alpha)/(1-\alpha)$，
高端剩余方差仍为 $o((a/H_0)^\kappa)$。按该文最后一节估计，存在确定时刻 $a\le u\le H_0$，满足单壳最大对数曲率至少 $\kappa-1$ 的概率
$$
                  p\ge H_0^{-(1-\alpha)\kappa-5/2+7\alpha/4-o(1)} .
$$
缓慢取 $\alpha\uparrow2/3,\ \kappa\uparrow2$，则 $p\ge T^{-2-o(1)}=H^{-o(1)}$。在原总盒的单位下时刻为 $s_*=uH/H_0$，满足所需范围。

## 同一报告的计数

在总盒中按间距为 $\ell$ 的充分大固定倍数的立方阵列，平移这一局部壳。因平移不变性，所选时刻对所有位置共用。令 $I_j$ 为对应曲率事件的指示。给定真自旋后观测噪声独立，故按[块最大相关 (1)](../../continuity/maximal.md)对两个条件概率估计，$|\operatorname{Cov}(I_j,I_k)|\le C/(1+d(j,k))$，距离为阵列距离。于是
$$
        \mathbb E\sum I_j=mp,\qquad
        \operatorname{Var}\sum I_j\le C m^{5/3}=o(m^2p^2).
$$
这给 (1)。还可与总盒每一原始场坐标至多 $C\sqrt{b\log R}$ 的事件相交，概率仍趋一。
