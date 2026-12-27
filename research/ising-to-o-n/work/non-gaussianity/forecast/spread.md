# 正漂移时任意形状的三份窗都有幂增益

**研究推导，待复核。** 在[一枚自由端与三个磁势](capacity.md#结论)的 $N=3,4$ 设定中，取[四阶漂移](drift.md#结论)的平稳分量，磁盒增长幂为 $\beta\in(1,2]$，正漂移 $\lambda>0$。仍然先取格距极限，$S$ 是全部四阶型。以下在固定内紧集上成立。

## 结论

令
$$
       c_*=\min\left(\frac{\beta\lambda}{9-\lambda},
                     \frac{(3-\beta)\lambda}{9+\lambda}\right).
$$
这里 $\lambda\le 3(3-\beta)$，由[三四分量的尺度比较 (8)](drift.md#三四分量的一项充分条件)及两端增长可得。则对任意 $0<c<c_*$，置 $p=3/(\beta+c)>1$，有
$$
   \boxed{\quad
     |S(f,g;h,k)|+|A(fg;hk)|
          \lesssim_c\|f\|_{L^p}\|g\|_{L^p}\|h\|_{L^p}\|k\|_{L^1}.
          \quad}                                                   \tag{1}
$$
可任意选择最后一份窗。允许带号，形状任意。特别对两个固定光滑宏观窗，另两份变量的每种配对核都有密度，按第一变量取本质上确界、第二变量取 $L^{3/(3-\beta-c)}$ 范数仍有界。这里是严格超过磁核的可积幂。

同一个证明也适用于[零漂移](drift.md#结论)时的 $c<0$ 且 $0<\beta+c<3$，这时只用磁势卷积的一般界。若某个其它分量另有同一零场异轴符号，且连续极限上有相同的增长和正漂移条件，结论也照用。

## 固定第四端

对非负 $k$ 写
$$
        D_k(f)=S(f,f;f,k),\qquad H_k(f)=D_k(f)^{1/3}
                            \quad(f\ge0).
$$
由[两次 Cauchy (2)](capacity.md#两次-cauchy)，其中代数部分可用任何非负 $a,u$，有
$$
           S(f,f;h,k)\lesssim H_k(f)^2 H_k(h).
$$
固定最后一对再取一次 Cauchy，得
$$
       0\le S(f,g;h,k)\lesssim H_k(f)H_k(g)H_k(h).                    \tag{2}
$$
因此 $H_k(\sum_i f_i)\lesssim\sum_i H_k(f_i)$，常数与项数无关。事实上直接展开三个槽并用 (2) 即可。也允许正积分及单调极限。以下归一 $\int k=1$，定常数时把内紧集略微放大。

任取 $b<\beta$ 充分接近 $\beta$，$l<\lambda$ 充分接近 $\lambda$，写 $\delta=b+l/3$。则
$$
        H_k(f)\lesssim\|G f\|_\infty,\qquad
               H_k(B_s(y))\lesssim_{b,l} s^\delta
                                  \quad(0<s\le s_0).              \tag{3}
$$
首式见[三份磁势 (1)](capacity.md#结论)。次式把 $k$ 分割成有限份，每份支在半径 $s$ 的球内，各自按质量归一。因 $D_k$ 对 $k$ 正线性，只须处理其中一份。平移平均和平移不变性给出
$$
       D_k(B_s(y))
          \le S(B_{2s}(y),B_{2s}(y);B_{2s}(y),\bar k),
       \qquad \bar k=\frac{\mathbf1_{B_s}}{|B_s|}*k .
$$
$\bar k$ 支在半径 $2s$ 的球内，且 $\|\bar k\|_\infty\lesssim s^{-3}$。用[四窗比较 (2)](../frame/product.md#有限图不等式)将两处球分开，就得
$$
           D_k(B_s(y))\lesssim s^{-3}d(B_{2s})
                        \lesssim_{b,l} s^{3b+l}.
$$
末式用[尺度换算 (7)](drift.md#缩回一座内盒)及磁盒增长。固定倍率内半径可变，三份小窗的位置无需与第四份靠近。这就证明 (3)。

## 稀疏部分与球覆盖

给定 $0<c<c'<c_*$，令 $d=\beta+c'$，$b,l$ 足够接近各自上限，特别使
$$
       b<d<\min\left(\frac{3b}{3-l/3},
               \frac{3\delta}{3-b+\delta}\right).
                                                                    \tag{4}
$$
对可测集 $E$ 令 $|E|=r^3$，$r$ 充分小。以 $s$ 遍取不超过固定常数的全部二进半径，若
$$
                    |E\cap B_s(x)|\ge r^d s^{3-b}                  \tag{5}
$$
就把该球列入覆盖。因为 (5) 左侧至多 $\min(r^3,Cs^3)$，只需
$$
           c_0 r^{d/b}\le s\le r^{(3-d)/(3-b)} .
$$
在每一档上取极大互离子族，半径增至三倍后盖住该档全部球。所选个数至多 $r^{3-d}s^{b-3}$。故用 (3) 及 (2)，每一档这些球并集的指示费用 $H_k$ 至多
$$
                       C r^{3-d}s^{b+\delta-3}.
$$
在所列两个端点上，这个量至多 $C r^d$，分别等价于 (4) 的两条上界。在中间半径也成立。

去掉所有覆盖后令剩余为 $E_0$。对任意 $x$ 按二进环带分开 $G\mathbf1_{E_0}(x)$，用 $G(s)\lesssim_b s^{b-3}$ 和 (5) 的反向，每档至多 $C r^d$。极小档改用 $C s^b$ 求和，极大档用总质量 $r^3$ 及远处核有界。于是
$$
                   H_k(E)\lesssim (1+|\log r|) r^d .
$$
按大小分层或用层蛋糕公式，得到
$$
       H_k(f)\lesssim\int_0^\infty
             |\{f>t\}|^{(\beta+(c+c')/2)/3}\,dt
                      \lesssim_c \|f\|_{L^p}\qquad(f\ge0).
$$
最后一步在 $\|f\|_{L^p}=1$ 时对 $t\ge1$ 用 Chebyshev 即可。代入 (2) 得 (1)，带号及 $A$ 用展开和逐槽非负性。两变量密度的结论是 $L^p$ 对偶，可先对可数稠密子空间同时取一份满测集。

## 低磁幂的奇异值

若 $1<\beta<3/2$，取如上的 $c$ 且 $\beta+c<3/2$。任取两根固定宏观窗，余两根的位置核算子在局部二阶空间上满足
$$
                  s_n\lesssim_c n^{-(\beta+c)/3}.                  \tag{6}
$$
确实每一行和每一列在 $L^q$ 有一致上界，$q=3/(3-\beta-c)<2$。截去模大于 $H$ 的部分，截去项的绝对行列和均为 $O(H^{1-q})$，故算子范数也是该阶。剩余项的 Hilbert–Schmidt 范数为 $O(H^{1-q/2})$。取 $H=n^{1/q}$ 再用第 $n$ 个奇异值至多为平方和范数除以 $\sqrt n$，得 (6)。

对[磁频率的归一](projection.md#频率平均)，这还说明两种配对和任意固定宏观窗下
$$
    \frac1{L^3}\sum_{|j|\le L}
       \frac{|S(a,b;h_j,\bar h_j)|+|A(ab;h_j\bar h_j)|}{p_j}
                                            \lesssim_\epsilon L^{-c+\epsilon}.
$$
把 $h_j$ 的固定光滑包络放进核两端，保持 (6)。任意 $O(L^3)$ 个正交向量的对角值绝对和至多为同数目的首批奇异值之和，由奇异向量分解及 Bessel 不等式即可。用 $p_j\gtrsim_\epsilon L^{-\beta-\epsilon}$ 代入即得。这一步对 $A$ 也取了绝对值，未用它的二次型定号。
