# 远端先反射再作差

研究推导，待复核。沿用[双窗口](weak.md)的 $m_*=0,\ \beta\in\mathcal D_N$，$N$ 足够大。$N$ 的对数幂及各固定常数在 $\lesssim_*$ 内省略。对两个不同远端 $a,a'$ 取
$$
       H=\min(|a|_\infty,|a'|_\infty,N^{13/20}),\qquad
       \min(g(a),g(a'))\ge N^{-14}.
$$
则
$$
  \boxed{\qquad
   \left|\frac{\beta\mathcal Lg(a)}{g(a)}
              -\frac{\beta\mathcal Lg(a')}{g(a')}\right|
                           \lesssim_* H^{-2}.\qquad}                 \tag{1}
$$
要点是 $D_0$ 在远端反号时不变。在局部方程中先作此平均，可以在原点附近把响应差再降低一阶。以下假设 $H$ 大于所需固定对数幂，其余情形由粗界成立。

## 双窗口界在两个核上的使用

写 $r=\lfloor c H/L^5\rfloor$，在需要时将 $c$ 改成更小的固定常数。[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md) $T^{z,r}_{ij}$ 中置 $s=\max(\langle i-z\rangle,\langle j-z\rangle)$，$u=\langle i-j\rangle$，两者也表对应二进尺度。测试大小为 $O(s^{-4}/u)$，在尺度 $u$ 光滑。一层的绝对质量至多 $C u^2/s$。应用[双窗口 (1)](weak.md#结论)需把这两指标都展宽到尺度 $u$，可用两组光滑分格，格对数至多 $C(s/u)^3$。因此
$$
     \left|\sum_{ij} T^{z,r}_{ij}E_{ij}\right|
         \lesssim_*\sum_{s\lesssim r}\sum_{u\lesssim s}
                         \frac{u^2}s(u^{-2}+N^{-1})\lesssim_* 1.     \tag{2}
$$
只保留 $s\ge l$ 的层，费用为 $\lesssim_* 1/l+r/N$。同理对 $b(\mathcal L_i+\mathcal L_j)$ 的六维格林核 $H_6$，乘光滑截断于半径 $r$ 内并平移至任意内点对后，测试 $E_{ij}$ 的费用为
$$
              \lesssim_* \sum_{s\lesssim r}s^2(s^{-2}+N^{-1})
                                      \lesssim_*1+r^2/N.              \tag{3}
$$
这里 $s$ 改为距观察点对的六维二进距离，不再需要第二个尺度，核的每阶差分上界为 $C_k s^{-4-k}$。

## 允许稍微偏心的对称源

后面有一次把原点平移到近点 $v$ 的操作。因此此节允许 $|v|_\infty\le C H^{6/13}$。以
$$
             \frac{C_{0,a-v}+C_{0,-a-v}}{2g(a)}
               -\frac{C_{0,a'-v}+C_{0,-a'-v}}{2g(a')}
$$
代替单份 $C_{0a}/g(a)$，所得 $R,D,B,W,E$ 均用前缀 $\Delta$ 表示。$D$ 中的接触常数也按相同规则线性组合，即对端点 $a-v$ 用系数 $g(a-v)/(2g(a))$ 乘原来的 $D$，其余类推。由[相对变化 (2)](weak.md#尺度及记号)，四个系数有界且新远点二点均至少 $N^{-15}$；其证明中的一次差分界也给 $g(a-v)/g(a)\to1$，因为 $|v|/H\to0$。于是 (2)、(3) 对 $\Delta E$ 成立。由[响应方程 (2)](response.md#两次求导)，
$$
    b\mathcal L_i\Delta R_{ij}
        =\mathbf1_{i=0}\Delta w_j -\Delta D_i\,g(i-j)+N^{-1}\Delta E_{ij},
       \qquad
      |\Delta w_j|\lesssim_*(\langle j\rangle^2+|v|^2)/H^2 .           \tag{4}
$$
最后一项上界用 $j+v$ 的偶差分。

先在 $Q_{4r}$ 内对任何 $z$ 用半径 $r$ 的对角测试，得到
$$
       |\Delta D_z|\lesssim_* H^{-2}+N^{-1}
                    +\frac{|v|^2}{H^2\langle z\rangle^2}.            \tag{5}
$$
确实左侧分部费用 $\lesssim_* r^{-2}$。可按[响应方程的分部界 (5)](response.md#对角测试的权)证明，对 (3) 的点态权在半径 $r$ 截断以外还多出 $N^{-1/2}$ 常数，直接用它会损失。这里改用[双窗口 (4)](weak.md#矩形测试的计算)。在分部后的修正项，权为 $O(r^{-7})$，两指标在尺度 $r$ 光滑，故费用 $O_*(r^{-2})$。主项的未截断部分为零对角，余下 $s\asymp r$，大小为 $O(r^{-5}u^{-2})$，对两指标用尺度 $u$ 的窗口，给
$\lesssim_* r^{-2}\sum_{u\lesssim r} u/u\lesssim_* r^{-2}$，所需核导数见[双窗口内测试](weak.md#在插入端作第二次测试)。零行源项用该行绝对和 $\lesssim \langle z\rangle^{-2}$、二次矩 $\lesssim L$（指关于 $j$ 的矩）。$\Delta E$ 用 (2)。把 $g$ 换成 $G$ 的费用至多
$$
   \frac{C L^C}N\sum_{i\in Q_r(z)}
       \langle i-z\rangle^{-2}
       (\langle i\rangle^{-2}+N^{-1}+H^{-2})\lesssim_*1/N
$$
由[旧尺度界 (3)](weak.md#尺度及记号)即得。这就证明了 (5)。

## 近对角的二点积响应差

令 $P=H^{6/13},\ h=H^{8/13}$。对 $P\le t\le C h$、$p,q\in Q_t$ 有
$$
             |\Delta R_{pq}|\lesssim_* H^{-1}+t^2/H^2+t/N.           \tag{6}
$$
这里和下文 $N\ge H^{20/13}$。对 (4) 作两变量相加的六维格林反演，取观察点对 $(p,q),(q,p),(p,p),(q,q)$ 的混合差，利用[局部能量的对角消失](interior.md#局部方程的反演)。可以直接对每一对用相同的平移截断格林核，余下的平滑平均是尺度 $r$ 的光滑权，按[双窗口 (4)](weak.md#矩形测试的计算)只需 $O_*(1/r)$。

* 右端 $\Delta E$ 即使不取混合差，(3) 除以 $N$ 也只需 $O_*(1/N+r^2/N^2)\lesssim_*H^{-1}$。
* 对 $\Delta D_i$ 的常数界部分，由 $g(i-j)\lesssim1/\langle i-j\rangle$ 及[混合差分证明](interior.md#局部方程的反演)，花费至多 $C L^C t(H^{-2}+1/N)$。具体地离任一观察点对 $O(t)$ 以内各核分别估，六维层 $s$ 的费用至多 $C s(H^{-2}+1/N)L^C$；更远处再乘 $C t^2/s^2$。对 $|v|^2/(H^2\langle i\rangle^2)$ 部分在每个核上直接作绝对和，六维半径 $s$ 内 $\sum \langle i\rangle^{-2}\le C s^4$，故只需 $O_*(|v|^2/H^2)$。
* 两组接触源项对每一核分别用 (4) 的上界，在层 $s$ 上只余 $O(s^3)$ 个位置，故代价至多 $C L^C s^{-1}(s^2+t^2)/H^2$，求和得 (6) 所写的量。

特别当 $p,q,v\in Q_{CP}$ 时，(6) 为 $O_*(P^{-2})$。

## 三点积响应差

以下仍用 $\Delta$，但取 $v=0$。若 $z,j,k\in Q_{CP}$，有
$$
                          |\Delta W_z^{jk}|\lesssim_* P^{-2}.         \tag{7}
$$
以 $T^{z,h}$ 测试[两次求导方程 (3)](response.md#两次求导)之差。先看左侧，把 $b\mathcal L_i$ 分部后，可对 $\Delta B^{jk}_{il}$ 的两个活动指标 $i,l$ 同时作尺度 $u$ 的平均，得 $O_*(1/\sqrt u)$，由[窗口计算](weak.md#矩形测试的计算)，这里两个插入端 $j,k$ 均固定。按 (5) 证明中同样的分层，费用至多
$$
         C L^C\left(h^{-3/2}+h^{-2}\sum_{u\lesssim h}\sqrt u\right)
                               \lesssim_* h^{-3/2}=P^{-2}.
$$
右侧将 $g$ 换成 $G$ 以提取 $\Delta W_z^{jk}$ 的误差及所有 $O(N^{-1})$ 项由粗界至多 $C h/N\le C P^{-2}$。$\Delta D_i A^{jk}_{il}$ 也由 (5) 及 $A$ 粗界至多 $C L^C h(H^{-2}+N^{-1})$。

对 $\lambda_i^{jk}\Delta R_{il}$，用[单次对角比较 (3)](cancel.md#归纳时的局部估计)。在 $s=\max(\langle i-z\rangle,\langle l-z\rangle)$ 一层，
$$
       \sum_{\rm layer}|T^{z,h}_{il}|\,|\lambda_i^{jk}|
                      \lesssim 1/s+s/\sqrt N .
$$
这是因为该层在每个 $i$ 上的行绝对和至多 $C/s^2$，而平移后的二次倒数在 $s$ 盒内总和至多 $Cs$。$s\lesssim P$ 用 (6) 的 $O_*(P^{-2})$ 界。余下的层用 (6) 取 $t=C s$，总费用
$$
    \lesssim_*\sum_{P\lesssim s\lesssim h}
       (s^{-1}+s/\sqrt N)(H^{-1}+s^2/H^2+s/N)
                       \lesssim_* P^{-2}.
$$
最靠近上限的项 $h^3/(H^2\sqrt N)\le H^{-12/13}$。

最后看三个指定行。每一行只需 $l\in Q_{C'P}$ 时的逐项 $O_*(P^{-2})$，因为 $C'$ 可取为比 $C$ 大的固定常数，余下的单行绝对和至多 $C''/P^2$。两个插入端的行按 (6) 即得。原点行除了 $\Delta R_{jk}$ 乘二点以外，余下为
$$
       \Delta\left[\frac N{g(a)}
                              \operatorname{Cov}(C_{al},C_{jk})\right].
$$
将 $l$ 平移到原点，这正是前两节 $v=l$、两标签 $j-l,k-l$ 的 $\Delta R$，原分母不动。由 (6) 得所需，证完 (7)。

## 回到原点

现在对 (4) 用中心零、半径 $r$ 的对角测试。左端及源项如 (5) 至多 $O_*(H^{-2})$。将 $g$ 换成 $G$ 的费用这次用已经得到的 (5)，$v=0$，故为
$$
             O_*(r(H^{-2}+N^{-1})/N)\lesssim_* H^{-2}.
$$
对 $\Delta E$ 先在 $\max(\langle i\rangle,\langle j\rangle)\lesssim P$ 取 (6)、(7)，测试绝对质量 $O(P)$，故代价为 $O_*(1/P)$。余下用 (2) 的后半段，也是 $O_*(1/P+r/N)$，分界用光滑二进层。于是
$$
     |\Delta D_0|\lesssim_* H^{-2}+(NP)^{-1}+r/N^2
                                     \lesssim_* H^{-2}.
$$
原点的 $D_0$ 在反射 $a\mapsto-a$ 下不变，由[原点恒等式](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)即得 (1)。
