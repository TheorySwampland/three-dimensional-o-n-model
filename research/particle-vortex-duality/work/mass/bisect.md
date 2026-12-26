# 中垂面上的单位荷与可见磁质量的全距离下界

**条件定理，研究推导待复核。** 取[纯热磁空间的单位荷](rapid.md)的条件。特别用[重构的热磁流](../radial/field.md) $W$ 及其[单位电荷 Ward 恒等式](../radial/ward.md)，把非零磁荷常数归一成一。临界磁共形输入 M，$1/2<\Delta<1$，热尺度上指数 $d_0<2$。临界中性通量的输入见[局部检验](../radial/neutral.md#临界单镜条件)。另一种充分条件是[临界原流投影取等](sharp.md)，此时直接取 $W=j$ 并用同一热磁制备。这里没有证明这些临界条件。

沿真实齐次升温共同列，$G(L)=G_t(L)$ 是热磁点积二点，$M=M_\Phi$ 是可见磁质量，即 $-\lim_{L\to\infty}L^{-1}\log G(L)$。原格轴向质量乘格距分母的极限为 $\mu=\mathfrak m(t)$。本页不预设两者相同。

## 结论

任取
$$
        1<\theta<2(3-d_0)-1,\qquad
                 a=2+\frac{2-2\Delta}{\theta}<3 .
$$
有
$$
  \boxed{\qquad
       c L^{-a}(1+ML)^{3-a}e^{-M L}
                \le G(L)\le C L^{-1} e^{-M L}\qquad(L\ge1).
       \qquad}                                                       \tag{1}
$$
常数可以在实升温剂量紧段上共用。上界还可取 $C L^{-2\Delta} e^{-M L/2}$。于是
$$
 \boxed{\begin{aligned}
        M>0
         &\quad\Longleftrightarrow\quad
                 \int_{\mathbb R^3} G(|x|)\,d^3x<\infty\\
         &\quad\Longleftrightarrow\quad
                 \liminf_{L\to\infty} L^a G(L)=0\\
         &\quad\Longleftrightarrow\quad
                 \liminf_{H\downarrow0} H^{-6/(6-a)}\Psi_t(H)=0 .
 \end{aligned}}                                                       \tag{2}
$$
这里 $\Psi_t$ 为临界磁单位下的真实磁增压。正质量时，对 $ML\ge1$ 有 $G(L)\ge c M^{3-a}L^{-(2a-3)}e^{-ML}$。没有要求磁谱底有原子。本页将[伸展指数二分](rapid.md)提升为真正的指数率估计。若还不能证明 $M=\mu$，(2) 自身不把 $\mu>0$ 从有限磁化率推出。

## 宽板上的磁包替换

令 $J_h$ 为[固定腿数的磁包](../radial/purity.md#固定磁腿数的任意精度制备)，$h$ 为物理半径，制备精度取充分高。记 $B_u(F)$ 为以中心时刻两侧各留宽 $u$ 的点板，在反射空间中由严格正时间磁词定义。对 $W$，这就是点场左右各乘 $e^{-uH_{\rm time}}$，带相应的 Wick 因子。对 $J_h$ 留 $u>h$ 后中间是有限宽度的欧氏插入。固定 $u_0>0$，有
$$
         \boxed{\qquad
       \|B_u(W_i)-B_u(J_{h,i})\|
                  \le C_{u_0} u^{-3/2}h^{\theta/2}
                      \quad(u\ge u_0,\ 0<h<h_0(u_0)).
           \qquad}                                                   \tag{3}
$$
这里不是只对点板作用于真空的界，左右还要放置两枚外磁腿。

给出证明。先作 $D_h=J_h-J_{h/2}$。由[相邻两包的反射估计 (2)](../radial/field.md#两个不同宽度的单镜界)和[低质量谱 (5)](../radial/longitudinal.md#纵谱的高质量尾)，对距镜面 $s\ge s_0>0$ 有
$$
               t_s(D_h)\le C_{s_0}s^{-3/2}h^{\theta/2}.
$$
$s\le1$ 时提高固定制备精度即可。$s>1$ 时，低质量段在正时间传播后平方至多 $C s^{-3}h^\theta$，余段给 $C h^{-4}\exp(-s/h^{1/(1+\epsilon)})$，见[反射范数中的两条跨组线](rapid.md#反射范数中的两条跨组线)。同一估计对每一分量成立。

取 $l=u/100$，$s_0$ 固定小于 $u_0/1000$。在实际温度的原格点，以 $\mathcal N_l^b$ 记物理半径 $l$ 的四倍自由盒内对整壳的预测一阶范数。由[传递到自由盒 (3)](../radial/field.md#单镜传到自由盒)，从起步半径 $s_0$ 有 $O_{s_0}(h^{\theta/2})$，必要时减小 $s_0$ 至小于一。再按[单镜到整壳任意幂 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)，在 $s_0$ 至 $l$ 用幂二，得
$$
              \limsup_{R\to\infty}\mathcal N_l^b(D_{h;R})
                              \le C_{u_0} u^{-3/2}h^{\theta/2}.
                                                                    \tag{4}
$$
中间镜距的上确界先在固定 $u,h$ 上取最大项子列，用其极限距离的 $t_s$，与该页 (3) 的传递相同。外侧大半径不需临界温度窗，真实耦合低于临界，补边至临界即有全尺度小接线及固定比例切口界。

将 $D_h$ 的同一分量放在彼此相距 $2u$、空间位置相同的各个中间时刻，两端放一对反射共轭磁词，距中间插入至少 $u$。对每个中间点单独取半径 $l$，先在原格按[分盒预测 (3)](../thermal/pair.md#用自由盒一阶范数预测多个标签)估计，再送格距。外端各给固定有限的费用，独立于中间个数。中间 $m$ 份的费用至多
$$
                    \left(C_{u_0} u^{-3/2}h^{\theta/2}\right)^m .
$$
全程是每点一个固定倍率的切口，故括号内无 $m$ 因子。与[点板的幂估计](../radial/field.md#点板局域性与真空空间)一样，法向分量乘虚单位后给对称板，取 $m$ 为偶数。若一份磁包内部各腿用实际点时间积分，先与严格在板外的点词配对，反射范数由另一份分离包给出，故作用所得向量是点词的范数极限。反复插入有限份时保持正隙。对任一点词向量 $v$，$\|B_u(D_h)^k v\|$ 的对数凸性和 $2k$ 份的上界给
$$
                    \|B_u(D_h)v\|
                     \le C_{u_0}u^{-3/2}h^{\theta/2}\|v\|.
$$
有限线性组合相同，由稠密性延拓。沿 $h,h/2,\ldots$ 对算子范数求和，在严格正隙的矩阵元上极限已由[各个点独立缩宽](../radial/field.md#各个点独立缩宽)识别成 $W$。这就得到 (3)。

## 正谱和一个自适应板宽

由标量正谱及空间旋转，有
$$
                G(L)=\frac1{4\pi L}\int e^{-mL}\,d\sigma_t(m),
                 \qquad \inf\operatorname{supp}\sigma_t=M .
$$
参见[磁标量的质量谱](tail.md#一个有限阶位移矩或一批非零频率)。$G$ 严格正、非增、对数凸。在紧剂量段内，$G(1)$ 有正下界和有限上界。下界可在更小的同一固定距离用[热磁二点保正](../thermal/hot.md#小窗定量稳定性)，再用正谱的对数凸及临界上盖外推，任一固定距离也成立。故 $M$ 和 $-(\log G)'$ 在 $L\ge1$ 一致有上界。由正谱首式直接得 (1) 两种上界，后者只需留一半时间并用临界上盖。

选共同常数 $C_*>0$，使
$$
        Q(L)=\log(C_*/G(L))\ge1\quad(L\ge1),\qquad
        D(L)=1+Q(L)-Q(L/2)\quad(L\ge2).
$$
$Q$ 递增凹，且
$$
            1+ML/2\le D(L)\le C L .
$$
取
$$
                       u=\frac{L}{32D(L)} .
$$
此时 $u$ 有一致正下界，可作 (3) 的 $u_0$。凹性给
$$
            Q(L)-Q(L-2u)
                    \le (4u/L)\big[Q(L)-Q(L/2)\big]\le1/8 .
                                                                    \tag{5}
$$
因此在中点把两份外腿各往内缩 $u$，联合的二点上盖只损失常数。另在 $r\ge L/2,\ L\ge4$ 和 $h\le1/2$ 有
$$
          G(r-h)\le C e^{-M(r-L/2)}G(L/2),
                                                                    \tag{6}
$$
由 $-(\log G)'\ge M$ 及在 $[1,\infty)$ 的一致上界。

## 读一张正好平分的通量面

在 $0,L e_0$ 放不同色磁腿，读 $W$。取长方体
$$
             [-4L,L/2]\times[-4L,4L]^2 .
$$
由[单位磁荷](../radial/ward.md#任意位置及碰撞)，穿过其边界的有向通量配对的模为 $G(L)/2$。可光滑逼近指标，因边界同两磁腿有正距，核在邻域连续。记 $k=a-2>0$。

对于除时间 $L/2$ 外的五个面，在距该面 $2L$ 处取平行镜面，将 $W$ 与两端分开。两磁点的反射范数至多 $C G(4L)$，由异色 Wick 即得。按[点流反射界 (1)](rapid.md#反射范数中的两条跨组线)，五面通量之和的模至多
$$
             C L^{2-b} G(2L)^\sigma G(4L),\qquad
       \sigma=\frac{\theta}{\theta+4-4\Delta},\quad
                 b=3(1-\sigma)/2,\quad
                       (2-b)/\sigma=a .
$$
若此项至少 $G(L)/4$，用 $G(4L)\le e^{-3ML}G(L)$ 可得
$$
                         G(L)\ge c L^{-a}e^{3ML/\sigma}.           \tag{7}
$$

其余情形，时间 $L/2$ 的通量模至少 $G(L)/4$。令 $z$ 为这张面上的空间坐标，$r=(L^2/4+|z|^2)^{1/2}$。允许对每个位置分别选择 $0<h<h_0$，因为以下只估计原流场 $W$ 的点值，不对磁包求散度。用 (3) 在 $W_0(L/2,z)$ 与两侧各一枚磁腿之间读出
$$
 \begin{aligned}
  &\left|\langle (W_0-J_{h,0})(L/2,z)\Phi^1(0)\Phi^2(L e_0)\rangle\right|\\
  &\hspace{28mm}\le C u^{-3/2}h^{\theta/2}G(L-2u)
       \le C u^{-3/2}h^{\theta/2} G(L).
 \end{aligned}                                                       \tag{8}
$$
要点是板的两侧各为一枚真空磁向量，其范数各是 $\sqrt{G(L-2u)/2}$，不随横移改变。若两侧长度不等，此积一般不能用同一个 $G(L)$ 支付。最后一步用了 (5)。

磁包本身的每个单项式，先在两种内部反射下取奇部分。必须各有一条磁边连到一个外点，包内其余配对由临界上盖统一支付。因此
$$
    \left|\langle J_{h,0}(L/2,z)\Phi^1(0)\Phi^2(L e_0)\rangle\right|
               \le C h^{2\Delta-2}e^{-2M(r-L/2)}G(L/2)^2 .          \tag{9}
$$
这里对两条长边用了 (6)，包内腿相互分离由固定核保证。

取小常数 $\epsilon>0$，
$$
    h=h_*\exp[-M(r-L/2)],\qquad
             h_*^\theta=
               \frac{\epsilon(1+ML)^2}{L D(L)^3}.
$$
按 $D(L)\ge1+ML/2$ 可要求 $h_*<\min(h_0,1/2)$。在本面上 $r-L/2\ge c |z|^2/L$，对任一固定 $c'>0$ 有
$$
       \int_{[-4L,4L]^2}e^{-c'M(r-L/2)}\,d^2z
                              \le C_{c'}\frac{L^2}{1+ML}.
$$
故 (8) 的积分至多 $C\sqrt\epsilon\,G(L)$，取 $\epsilon$ 足够小可吸收。在 (9) 中剩余的指数系数为 $2\Delta>0$，从而
$$
            G(L)\le C\frac{L^2}{1+ML}\,h_*^{2\Delta-2}G(L/2)^2 .
$$
代入 $h_*$ 给出
$$
        \boxed{\qquad
          G(L)\le C L^{a}\,
                \frac{D(L)^{3k}}{(1+ML)^{1+2k}}\,
                               G(L/2)^2 .
             \qquad}                                                \tag{10}
$$
若先前已有 (7)，同一式直接由 $G(L/2)\ge G(L)$、$D(L)\ge1$ 及指数压过多项式得到。

## 二进迭代时去掉对数

写 $p=3k,\ v=1+2k$，则 $p-v=a-3<0$。在 (10) 取对数，沿 $2L,4L,\ldots$ 迭代，因 $Q(2^jL)/2^j\to ML$，对 $L\ge4$ 有
$$
       Q(L)\le ML+a\log L+C+
            \sum_{j\ge1}2^{-j}
                  [p\log D(2^jL)-v\log(1+2^jML)].                   \tag{11}
$$
先用 $D(s)\le C s$ 得 $Q(L)\le ML+(a+p)\log L+C$。又由凹性和 $Q(1)\ge1$，$Q(2^jL)\le2^{j+1}Q(L)$。代回 (11) 并用 $1+2^jML\ge1+ML$，得到
$$
        V(L)=Q(L)-ML-a\log L-(p-v)\log(1+ML)
                       \le C+p\log\log(2+L).
$$
确实 $Q(L)\le C(ML+\log(2+L))$，除以 $1+ML$ 至多 $C\log(2+L)$。

对任意 $0<\epsilon'\le1$，在 $[4,\infty)$ 取 $V(L)-\epsilon'\log L$ 的最大点 $L_*$，由上式存在。对全部 $j\ge1$，
$$
 \begin{aligned}
       Q(2^j L_*)-Q(L_*)
          &\le M(2^j-1)L_*+(a+\epsilon')j\log2,\\
                   D(2^jL_*)&\le Cj(1+2^jML_*).
 \end{aligned}
$$
第一行用 $p-v<0$ 丢去一项，第二行用 $Q$ 不减。由 (11) 得
$$
       V(L_*)\le C+\sum_{j\ge1}2^{-j}p\log(Cj)\le C'.
$$
其中 $\log(1+2^j ML_*)$ 的总系数为负，换成 $\log(1+ML_*)$ 给上界。故 $V(L)-\epsilon'\log L$ 在全段有同一上界，令 $\epsilon'\downarrow0$ 即得 (1)。小距离用紧剂量的共同磁信号。按[热磁化率及压强差分](sharp.md#零场和非零场的读数)，其中只需把 $\mu$ 改写成 $M$，便得 (2)。

因此 $M$ 是 $-\log G_t(L)/L$ 关于剂量的局部一致极限，误差 $O(\log(2+L)/L)$。热磁分离核沿移动剂量连续，见[真实升温磁律](../thermal/hot.md#同一原列的结论)及[固定正隙分离核](../radial/field.md#各个点独立缩宽)。于是 $M(t)$ 连续且由 Ginibre 不减。若仅使用这些纯磁结论，仍要分清 $M(t)$ 与[原流读出的真实质量](../thermal/rate.md#同一升温列的真实质量)。
