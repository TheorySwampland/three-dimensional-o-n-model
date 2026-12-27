# 把活动增键换成固定的单点易面，允许另有被动场

后续的[向内抽样](inward.md)与[总响应](full.md)已将四分量的弱块比较推进至整个参数范围。[相界](graph.md)给出无余项的传递。

研究推导，待复核。三维三、四分量，沿用[活动平面](transfer.md)与[单轴版本](axis.md)，在指数中另加
$$
                      u\sum_i a_i+h\sum_i Z_i,\qquad
               a_i=X_i^2+Y_i^2,\quad Z_i\in Q_i .
$$
$u,h\ge0$ 有固定上界，$\gamma\ge\kappa>0$ 在固定正紧段。下文以 $\mathcal M(\gamma,\kappa,u,h)$ 记加上活动场 $t\sum X_i$ 后每点体压强在 $t=0$ 的右导数。单点势只选择整个活动平面。本页不加平面内的单轴势。

## 真响应

在充分大偶周期取 $t=0$，记 $g=V^{-1}E|\sum P_i|^2$。有
$$
 \boxed{\begin{aligned}
    c\partial_u g&\le \partial_\gamma g\le C(\partial_u g+g),\\
   -\partial_\kappa g&\ge c\partial_u g,\qquad
   -\partial_h g\ge c h\partial_u g,\qquad
                          \partial_u g\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
下侧不等式只须[条件半径支付](../enhancement/passive.md#不动活动平面的上尾比较)。取活动两点的条件期望作递增测试，给定表后的活动角还有非负协方差。被动点积的条件均值对 $b_i=1-a_i$ 的偏导仍至少 $c b_j$，因为保留同向的场只使被动圆周或符号点积增加。被动单点均值对 $b_i$ 的偏导至少是自身除以 $2b_i$，由只留本点的场得到下界 $ch$。活动点积同理。单坐标条件密度与原先验一致可比。

列出第一行上界，即[真边比较](step.md)所需的补充。

* 势 $u a_i$ 并到真实单点先验，密度比一致有界。它等于常数减 $u |Q_i|^2$，故[两荷源稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)仍适用，包括任意有向活动偏移和额外的被动实场 $h$。被动配分的振幅格条件由有同向场时的角 Ginibre 或符号 Griffiths 保持，删边与单点变化费用仍有界。因此[大偏移强凸](strict.md)、[压强误差](tile.md)到[局部物理实验](local.md)的活动块证明都适用。称第一份被动块无荷时只指没有额外壳荷，公共真实场不删。所有角箭的标度、平移不变与散度只在活动块使用。
* 给定 $a_o=z$，对 $f(z)=E_zF$ 的导数另有一项来自被动场系数 $h\sqrt{1-z}$，符号有利。由[逐项正性](../anisotropy/replica.md#逐点展开)或[实号展开](../loading/sign.md#一个符号怎样入球)，被动场每枚在壳外各点等同一枚接到固定正端的被动边。低活动次数部分的 Beta 积分允许任意被动次数，单点势只改有界因子。
* 在[壳上反向比较](separate.md#反向保留同一个对角表达式)或[实轴修复](axis.md#反向修复)中，将壳上被动场也当作接固定端的键，作同一种单侧标号。圆周时固定端没有次序号，只要求壳端大小比充分小，一边估计常数不需要场有正下界。实号时取固定端的 $\delta=\sigma=1$，原实号积分在每处普通点为偶，因此 $\prod (\delta_i\delta_j)^{n_{ij}}=1$ 也包括场腿。其余树上修复不变。外壳以外的场留在各自一边。壳上不再带场的真实半径幂仍可独立积分，实轴的限制积分比较对这两种先验均成立。
* [停步上界](compare.md)换回两份独立先验时，第一份被动真实作用在 $o$ 单点变化仍有固定费用，活动有向表事件不读被动次数。近端付 $E F$ 的估计只放大活动边，故同样适用。余下的[网格搜索](step.md#所读资料与初值)不读被动场腿，采样区域内的真实活动净流仍无散。

所以 $t=0$ 时 (1) 对所有这些真实参数成立。

## 在各条参数路线上读出磁化

若有一条连续分段光滑路径，沿路径由 (1) 得
$$
                        \frac{d}{ds}g\le B(s)g
$$
且终点后可再单独增大 $\gamma$ 一个任意小但固定的区间、保有同一类型的积分上界（可用起点至各个新终点的不同路径），则 $\mathcal M_{\rm end}^2\le e^{\int B}\mathcal M_{\rm start}^2$，这里可取终点邻域路线费用上界再令邻域缩小。确实用[零场到体磁化的证明](transfer.md#另一方向只需在一小段被动键上平均)，仅把积分参数换成 $\gamma$。沿任一小段有
$$
          0\le\Delta_t E a_o\le C\partial_\gamma[p_L(t)-p_L(0)] .
$$
右边的积分至多 $Ct$。证明用条件活动配分比作递增测试及有场下真实活动点积的增益；给定半径时真实活动点积也不减。固定局部活动测试用[中性替换](transfer.md#另一方向只需在一小段被动键上平均)，被动场在两份积分中相同，在实轴时沿用[三分量替换](../loading/triple.md#一个任意中性读数)并按上节处理符号。零场红外界不受真实单点势或同向被动场影响。$\mathcal M$ 随 $\gamma$ 不减，故在终点右侧平均给所述结论。

于是对固定的 $\gamma,\kappa,h$，任意充分小 $s>0$ 都有
$$
 \boxed{\qquad
      \mathcal M(\gamma,\kappa,c s,h)
          \le\mathcal M(\gamma+s,\kappa,0,h)
          \le e^{C s}\mathcal M(\gamma,\kappa,C s,h) .
       \qquad}                                                     \tag{2}
$$
左边沿 $\gamma$ 增加同时 $u$ 以速度 $2c$ 下降直到零，取 $c$ 充分小。右边从 $u=C s$ 出发沿 $\gamma$ 增加同时匀速降 $u$，$C$ 取原系数两倍以上。两条路线因此都给最终 $\gamma$ 的右邻域留出余量。另有
$$
 \mathcal M(\gamma,\kappa,c s,h)
      \le \mathcal M(\gamma,\kappa-s,0,h),\qquad
 \mathcal M(\gamma,\kappa,c h^2, h)\le\mathcal M(\gamma,\kappa,0,0).
                                                                    \tag{3}
$$
前者增 $\kappa$ 同时增 $u$，后者增被动场 $h$ 同时增 $u$，各留一半余量增加 $\gamma$。后者可按 $h^2$ 计步。类似地，[固定温差结论](transfer.md#结论)在两端再加同一固定被动场仍成立。

三分量时还有
$$
       \mathcal M(\gamma,\kappa-s,0,h)
                         \le \mathcal M(\gamma,\kappa,C s,h) .       \tag{4}
$$
事实上[标量比较 (2)](../axis/comparison.md#标量比较)在任意非负有界的被动场成立，给 $-\partial_\kappa g\le C\partial_u g$。沿 $\kappa$ 下降同时降 $u$ 即得，同样留余量。因此三分量的三种扰动在是否能以任意小参数打开磁化方面等价。四分量这里只给 (2)、(3)，未给 (4)。在各向同性无序开带若每点的任何活动增键都给正磁化，(2) 迫使每点任意小的真实单点易面也有序，(3) 迫使任意小的被动减键同样有序。反向在三分量可由 (2)、(4) 推出。
