# 反向相对熵的完整距离幂

三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿用[位移信息](step.md)的 $L,r,s,u=r/L,v=s/L$ 和 $d=1/2+\epsilon<1$。一张坐标空带宽 $L\ge10\max(r,s)$，内端是半径 $r$ 格盒，另一端是半径 $s$ 格盒或完整半空间，后者省去 $s$。两端均可取子记录或各自经私有通道。以 $P$ 表联合律，$Q$ 表真实边缘积，$k=dP/dQ$。取
$$
      (A,\gamma)=
       \begin{cases}
           (u^{2d}v+uv^{2d},\,1+2d),&\text{两只真盒},\\
           (u^{2d},\,2d),&\text{真盒和半空间}.
       \end{cases}
$$
则对 $t\ge1$ 和 $0<p<\gamma$ 有
$$
      \boxed{\begin{aligned}
          Q\{k\le e^{-t}\}&\le C A\left(\frac{\log(e+t)}t\right)^\gamma,\\
          \int_{\{k<1/2\}}|\log k|^p\,dQ&\le C_p A,\\
          D(Q\Vert P)+D(P\Vert Q)&\le C A .
      \end{aligned}}                                                 \tag{1}
$$
两只盒的反向熵去掉[原先的对数因子](step.md#反向相对熵)，半空间的[极限结果](../locality/inverse.md)现在对所有格距成立。下文先作一项保留行均值的短步比较，再按两个盒各自的预测范数分区。

## 正转移的比值分区

设 $T$ 为概率空间上保正、半正定、自伴的 Markov 转移，$D,V\ge0$ 二阶可积，$\int D=1$。写 $w=\langle D,T^m V\rangle$，$m/3\le j\le m$ 为整数。任意 $b\ge1$ 有
$$
     \boxed{\quad
           \langle D,T^j V\rangle
           \le (1+b)w+
                      2b^{-1/2}\|D-1\|_2\,\|V\|_2 .
          \quad}                                                      \tag{2}
$$
令 $f=T^j V$，取 $g=f\,\mathbf1_{\{f>bT^m V\}}$。因 $2j\ge m-j$，谱比较和保正性给
$$
  \|g\|_2^4=|\langle T^j g,V\rangle|^2
       \le \|V\|_2^2\langle g,T^{m-j}g\rangle
       \le \|V\|_2^2\langle g,T^m V\rangle
       \le b^{-1}\|V\|_2^2\|g\|_2^2.
$$
又 $\int g=\int T^{m-j}g\le w+\|D-1\|_2\|g\|_2$，因为 $T^{m-j}g\le T^m V$。故对 $g$ 用一次中心化的 Cauchy，对 $f-g$ 用点态上界 $bT^m V$，得到 (2)。这一步把[短隙传递](../locality/product.md#向短隙传递)中的绝对门槛改为相对门槛，故可保留 $\|V\|_2$ 的原次方。

## 一侧好时按该侧固定输入

两只盒的边缘记为 $\mu,\nu$。在空带距两端各约 $L/6$ 处选整层，中间仍有 $m\asymp L$ 步。识别两层的真实空间 $L^2(\pi)$，$T$ 为一步正转移。以 $l_a,h_b$ 分别表示在第一端读到 $a$、第二端读到 $b$ 时，各自相邻的所选整层的条件密度，均相对 $\pi$。于是
$$
   k(a,b)=\langle l_a,T^m h_b\rangle,\qquad
         F_a=\|l_a-1\|_2,\quad G_b=\|h_b-1\|_2 .
$$
由[中间层的对角和最大相关界 (3)–(4)](box.md#整份真角与中间层)，
$$
     \int\min(F_a^2,F_a)d\mu\le C u^{2d},\qquad
     \left\|\int(l_a-1)\psi(a)d\mu\right\|_2
                              \le C\sqrt u\,\|\psi\|_{L^2(\mu)} ,
                                                                    \tag{3}
$$
另一端有同样的 $v,G$ 版本。若余量只与盒径成固定比例，第一式用固定比例界，第二式用平凡收缩，增大常数即可。

固定测试 $0\le H(a,b)\le1$，支在 $k\le e^{-t}$ 上，$t\ge1$。先取 $G_b\le1$，固定 $b$，置
$$
        p_b=\int H(a,b)d\mu,\qquad V_b=\int H(a,b)l_a d\mu,
                  \qquad w_b=\langle h_b,T^m V_b\rangle.
$$
此处把**整个另一端**先积分，而非固定两个字母再除以小概率。因 $w_b\le e^{-t}p_b$，有
$$
 \begin{aligned}
    \|V_b-p_b\|_2&\le C\sqrt{u p_b},\\
   (1-e^{-t})p_b&\le p_b-w_b\le C G_b\sqrt{u p_b},\\
            p_b&\le C u G_b^2,\qquad
                   G_b\|V_b\|_2\le C u G_b^2 .
 \end{aligned}                                                       \tag{4}
$$
末式用了 $G_b\le1$。在 $\Re z>0$ 上令 $H_b(z)=\langle h_b,T^{mz}V_b\rangle$，零谱取零。常数部分为 $p_b$，用 (4) 和 (2) 中门槛 $e^{2t/3}$ 分别得
$$
          |H_b(z)|\le C u G_b^2,\qquad
        0\le H_b(j/m)\le C e^{-t/3}u G_b^2
                       \quad(m/3\le j\le m).
$$
对 $G_b\le1$ 积分付 $Cuv^{2d}$。在 $G_b>1,F_a\le1$ 上按 $a$ 固定，将 $G_b>1$ 的限制放入 $H$，同样付 $C u^{2d}v$。

若 $F_a,G_b$ 都大于一，逐对用 (2)，取 $D=l_a,V=h_b$。这时 $\|D-1\|_2\|V\|_2\le\sqrt2 F_aG_b$。对原半平面的谱估计也可用 $1+F_aG_b$。由 (3) 的一阶部分按独立边缘积积分，此区费用至多 $C(uv)^{2d}\le C A$，短步上仍有 $e^{-t/3}$。

## 整个半空间

第二端可先投到其最靠近内盒的整层，余下外部即是私有通道。只在第一端留出一张中间层，取 $D=l_a$，$V=H(a,\cdot)$。对 $F_a\le1$，按 (4) 用 $u$ 换成一、$G_b$ 换成 $F_a$，只须 $\|V\|_2\le\sqrt{\int V}$，得每行费用 $C F_a^2$。若 $F_a>1$，则每行只须 $C F_a$，由 (2) 及 $\|V\|_2\le1$ 即得。积分后费用为 $C A$。任意私有通道后若重作测试，$D$ 仍取相应输出对整层的预测，$V$ 是给定外层后对通道平均的 $H$。所有范数估计保持。

## 保留小端幂的长距离传递

合并得在 $\Re z>0$ 有全纯函数 $J(z)$，取上述各区的配对积分之和。它在 $z=j/m$ 的值是将中间空隙改为 $j$ 格后同一联合测试的均值，并且
$$
        |J(z)|\le C A,\qquad
        0\le J(j/m)\le C A e^{-t/3}\quad (m/3\le j\le m).
$$
据[实区间插值和长距传递](reverse.md#实节点间的插值与长距传递)，对 $w=\min(t,L)$ 及整数 $l\ge1$ 有
$$
                       |J(l)|\le C A e^{-c w/l}.
$$
此处直接对 $J/A$ 作同一估计。新的总间隔至少 $c' lL$，独立边缘积不变，在这一位置由[两盒 Hellinger 界](box.md)或[半空间的界](decay.md)得
$$
                 Q(H)\le 2J(l)+C A l^{-\gamma} .
$$
取 $l$ 为 $c'' w/\log(e+w)$ 的下整，$c''$ 足够小，若结果不足一就取一。对 $H=\mathbf1_{\{k\le e^{-t}\}}$ 得 (1) 首式以 $w$ 代 $t$ 的版本。

当 $t>L$，不再以有限格距作实区间插值。由[整半空间的全部反向对数矩](half.md)有尾上界 $C_N t^{-N}$，其中 $N$ 可任取。因 $A\ge L^{-\gamma}$，取 $N\ge2\gamma$ 即得 (1) 首式。对 $1/2>k>e^{-1}$ 直接用 Hellinger 界，积分负尾即得次式。反向熵再用 $k\ge1/2$ 时 $k-1-\log k\le C(\sqrt k-1)^2$。正向熵由[两盒的互信息 (2)](box.md)及[半空间的互信息](decay.md)，其中 $(uv)^{2d}\log(e/(uv))\lesssim A$。由此得最后一式。
