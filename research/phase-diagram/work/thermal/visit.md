# 在正场开链上平均横向平方的分部测试

三维最近邻单位球面铁磁，固定 $3\le N<\infty$，$\beta$ 取任意正紧区间 $J$，齐次无量纲场 $0<h\le1$ 沿 $X$。$Y,Z$ 为另外两个正交坐标。先取边长 $L$ 的偶周期立方体，体积 $V$，概率 $\mu$。下文为研究证明，待复核。

## 结论

对所有确定的实表 $|f_i|\le1$，允许随 $L$ 变化，有

$$
 \boxed{\qquad
       \limsup_{L\to\infty}
            \frac hV\operatorname{Var}_\mu\left(\sum_i f_iY_i^2\right)
                 \le C_{N,J} h^{1/23}.
       \qquad}                                                       \tag{1}
$$

没有假设有序或磁化下界。[按条件磁化连通分量平均 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/component.md#结论)给出的幂次是 $1/81011$，同时覆盖较一般的观测。对确定的平方测试，原单元[横向共同转动](../../../ising-to-o-n/work/uniform-phase-diagram/arm/rotation.md#结论)结合[平方和 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)还给出更大的幂次 $1/18$。本页改用开链，可进一步处理[整张半径表上的非局部读数](radius.md#一次输运)。两次访问之间的一段改成 $Z$ 路，再接上两枚 $Y$ 标签之间的路，得到一条回到起点的横向标记路。因此能用[标记路的长度尾 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/visit.md#结论)。下一页给[不要求有序的变温估计](edge.md)。

## 条件圆周与每一次访问

给定 $X,Z$ 平面之外的全部投影 $z$，其中包括 $Y$。令 $r_i^2=1-|z_i|^2$，$\langle\cdot\rangle_r$ 为剩余圆周律，圆周半径 $r_i$，仍用原半径的 $X,Z$ 自旋分量。写

$$
 m_i=\langle X_i\rangle_r,\quad
 M_{ij}=\langle X_iX_j-Z_iZ_j\rangle_r,\quad
 H_i=h+\beta\sum_{j\sim i}m_j .
$$

在此页 $m_i$ 为条件均值。按[隐一平面的分部及平方恒等式](../../../ising-to-o-n/work/center-kernel/projection.md)，$w_i=\partial_i\psi$ 时

$$
 \begin{aligned}
   \mu\left[\left(\sum_i f_iY_i^2\right)\mathcal L\psi\right]
                   &=2\mu\sum_i f_i m_iY_i w_i^Y,\\
   \|\mathcal L\psi\|_2^2
     &\ge\mu\left[h\sum_i m_i |w_i|^2
                  +\beta\sum_{i\sim j} M_{ij}|w_i-w_j|^2\right].
 \end{aligned}                                                       \tag{2}
$$

边和中无向边计一次。像在投影律的零均值空间稠密。下面在第一行的右边另加条件随机图，所有关于该图的选择都在分部以后进行。

在条件圆周律中用普通两色配对。格边副本各给 $\beta$，场腿各给 $h$，同类副本用阶乘分母，每点 $2k$ 条腿的一份配对给 $r_i^{2k}/D_2(k)$，其中 $D_2(k)=2\cdot4\cdots(2k)$。每条闭环独立取 $X,Z$ 中一色，场腿之间的开链全为 $X$ 色。一条开链的每个经过配对算一次访问，计首尾，零步链有一次访问。以 $u_i$ 记给定 $z$ 后在 $i$ 的开链访问总数的期望。则

$$
       2u_i=h m_i+\beta\sum_{j\sim i}M_{ij},\qquad
       0\le M_{ij}\le m_i m_j,qquad
       M_{ij}\ge\tfrac12 m_i^3 m_j.                                 \tag{3}
$$

首式中场腿计数来自对场求导，开链上的格边副本期望是 $\beta M_{ij}$，由[删去一份副本 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/anchor.md#一开链上的边副本)同样计数，两端互连的测试腿在 $X,X$ 和 $Z,Z$ 两个读数中相抵。中间一式用[实场比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，这里 $Z$ 是未用的轴。末式用[两根隐轴 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/component.md#一两根隐轴)，即 $mm^{\mathsf T}-M\succeq0$ 与 $M_{ii}\ge m_i^4$。

还需 $m_i\le C H_i$。按第一步拆开一枚 $X_i$ 标签至场腿的路径，有

$$
     m_i\le \tfrac12 r_i^2\left(h+\beta\sum_{k\sim i}m_k\right).
$$

为核对末式，把一枚 $X_i$ 标签沿配对走到场腿，零步及第一步去掉起始配对均给 $r_i^2/2$。剩余模型只在 $i$ 从二维升到四维，仍只耦合原平面，等于把半径改为 $r_i\sqrt U$、$U$ 在 $[0,1]$ 上均匀并按改后的配分乘权。配分不增，余下的一点 $m_k$ 不增，这是圆周 Ginibre 对余弦与余弦差的正关联。逐路公式也见[带访问的升维](../../../ising-to-o-n/work/phase-diagram/slice.md#三同一批长度的磁化响应)。

因此

$$
     c m_i^4\le c' m_i^3 H_i\le u_i\le C m_i .
$$

取 $0<\tau\le1$，置 $c_i=\mathbf1_{m_i\ge\tau}m_i/u_i$，零分母取零。下列三个界将分别用于起伏、短链和块常数

$$
           c_i^2 u_i\le C\tau^{-2},\qquad
           0\le c_i\le C\tau^{-3},\qquad
           c_i H_i\le C\tau^{-2}.                                   \tag{4}
$$

## 两次访问之间的路径

给定 $z$ 的图上沿开链 $P$ 的一个方向写 $x_0,\ldots,x_\ell$。两种方向都用，有序访问对 $a<b$ 于是恰好计每对不同访问的两种先后。记 $K_r^{[n]}(i,j)$ 为条件 $\langle Z_i Z_j\rangle_r$ 的配对展开，只留两标签间的步数属于 $[1,n]$ 的项。给定 $z$ 后有

$$
  \mathbb E_r\sum_{P,\,\text{方向}}
      \sum_{\substack{a<b\\ b-a\le n}}
        \mathbf1_{\{x_a=i,\ x_b=j\}}
                  \ \le\ H_i H_j K_r^{[n]}(i,j).                     \tag{5}
$$

这里 $i=j$ 也允许，但两次访问本身不同。具体地，剪去位置 $a$ 之前紧邻的格步副本，外侧留一枚 $X$ 标签，内侧换为在 $i$ 的一枚 $Z$ 标签，位置 $b$ 之后也作同样操作。若已经到链端，直接删去该端场腿，内侧仍留 $Z$ 标签。两内端之间的 $X$ 段改色为 $Z$，两外端的 $X$ 标签各自通到场。剪去的每个格步给 $\beta$，每个场腿给 $h$。副本或场腿相同时按有序选择抵消下降阶乘，新的两枚 $Z$ 标签分别编号，逆向接回恢复所标记的有向段。这样即使自交、端点重合也无需把两条外尾假定为独立。

固定 $Z$ 段为路径 $\gamma$。删掉这段后，余图如上按访问表 $v$ 在每点升到 $2+2v_i$ 维。确切地说，$D_2(v_i+k)=D_2(v_i)D_{2+2v_i}(k)$，故段的权与没有外标签时完全相同，只把剩余配分改成带外标签的配分。升维等价于独立取 $r'_i=r_i\sqrt{U_i}$，$v_i\ge1$ 时 $U_i\sim\operatorname{Beta}(1,v_i)$，否则 $U_i=1$，再按剩余配分加权。在每份 $r'$ 上，若有两枚外标签 $x,y$，要求它们各自接场的因子是 $M_{xy}(r')\le m_x(r')m_y(r')\le m_x(r)m_y(r)$。最后一步仍用圆周 Ginibre。若只有一枚，则只付该点的 $m$，没有则因子为一。对两侧的删边或场腿求和就是 $H_iH_j$，证得 (5)。

## 接成一条横向返回路

下文 $\mathbb E$ 包括原投影和条件图。固定任意按访问顺序分成的互不交段 $B$，每段长度按访问数计，不超过 $2n$。分段可读条件图和全部可见绝对值，不能读 $Y$ 的符号。则

$$
  \limsup_{L\to\infty}\frac1V\mathbb E
       \sum_{B}\left(\sum_{a\in B}
               c_{x_a}f_{x_a}Y_{x_a}\right)^2
                       \le C\left(\tau^{-2}+\tau^{-4}\sqrt n\right).
                                                                    \tag{6}
$$

访问次序可按开链任选一个方向，未被选入任何段的访问可以留空。平方的对角项按 (4)。其余项先取 $Y$ 符号的条件均值，该二点非负，因为给定其余变量及绝对值后是零场铁磁 Ising。$c_i$ 和条件图律都不读这些符号。故可去掉 $f$，放大到全部有序访问对且间隔至多 $2n$。按 (5)、(4) 只需证明

$$
       \limsup_{L\to\infty}
             \frac1V\sum_{i,j}
                     \mu\big(Y_iY_j K_r^{[2n]}(i,j)\big)
                         \le C\sqrt n.                              \tag{7}
$$

把可见部分也按坐标和边展开。这里 $K_r^{[2n]}$ 中的条件配分已由投影边缘中的配分约掉，故 (7) 中一般项恰为普通球面四标签 $Y_iY_j Z_i Z_j$ 的配对权，要求 $Z$ 段长在 $[1,2n]$。两对横向标签各自相连。删掉 $j$ 的 $Y,Z$ 标签，把它们的两个配对伙伴互配，原 $Z$ 路改成 $Y$ 色。这得到从 $i$ 到 $i$ 的带两枚编号 $Y$ 标签的路 $\gamma$，标记位置为原来 $Z$ 段的步数，约定起始标签为原 $Z_i$。若 $j=i$，仍按四个标签的编号操作，允许 $Y$ 段为零步。给定所得图和位置，可以把对应的配对拆开并恢复原图。点 $j$ 的球面因子原来比改后多一个分母 $N+2k$，$k$ 为改后的配对数，故原权至多为改后的权。其余闭环颜色不变。

因此固定 $i$ 后，(7) 内的 $j$ 和至多为 $\sum_{\gamma:i\to i}\min(2n,|\gamma|+1)w_L(\gamma)$。由[标记路长度尾证明](../../../ising-to-o-n/work/uniform-phase-diagram/arm/visit.md#只观察六张平面)，先固定每个整数 $l\ge1$，有限图长度大于 $l$ 的返回权上极限至多 $C/\sqrt l$。此处需要有限图上极限，可直接用所引证明中的六张镜面与盒内访问数估计，先取盒长 $\lfloor\sqrt l\rfloor$ 再送 $L$。按 $l$ 从一求到 $2n$，补上零步和常数项即得 (7)。

## 沿链分段

回到 (2)，省略 $w_i^Y$ 的上标。$m_i<\tau$ 的部分由点质量项和 Cauchy 至多付 $\sqrt{V\tau/h}\,\|\mathcal L\psi\|_2$。其余部分精确等于

$$
             \mathbb E\sum_{P}\sum_{a\in P}
                          c_{x_a} f_{x_a}Y_{x_a} w_{x_a} ,
$$

这次每条链只计一个方向。总访问少于 $n$ 的短链全部另算，其访问数期望至多 $n hV/2$，因为每条链有两个场腿。由 (4) 及 $\sum_i u_i |w_i|^2\le C\sum_i m_i|w_i|^2$，短链项的绝对值至多

$$
                  C\sqrt{(V/h)h n\tau^{-6}}\,\|\mathcal L\psi\|_2 .
$$

把每条剩余链分成访问数在 $[n,2n]$ 内的连续段。写 $w_B$ 为每段的访问平均。先在每一段扣掉 $w_B$。由一维离散 Poincaré 不等式，

$$
   \mathbb E\sum_B\sum_{a\in B}|w_{x_a}-w_B|^2
       \le C n^2\mu\sum_{i\sim j}\beta M_{ij}|w_i-w_j|^2.
$$

确实每个使用的格步属于开链上的一个副本，其条件期望已在 (3) 计数。另一方面所有访问上 $c_{x_a}^2$ 的总期望至多 $CV\tau^{-2}$。故扣除后的费用至多 $C\sqrt V n\tau^{-1}\|\mathcal L\psi\|_2$。

剩下的段平均满足 $\mathbb E\sum_B n w_B^2\le C\mu\sum_i m_i w_i^2$，另一个因子用 (6) 除以 $n$。合用 (2) 的稠密性和以上各界，

$$
   \limsup_{L\to\infty}
      \frac hV\operatorname{Var}_\mu\left(\sum_i f_i Y_i^2\right)
     \le C\left(\tau + h n\tau^{-6}
                 + h n^2\tau^{-2}+\tau^{-4}n^{-1/2}\right).
$$

取 $\tau=h^{1/23}$，$n=\lceil\tau^{-10}\rceil$，右侧为 $O(\tau)$，即 (1)。
