# 低能量下整层低秩投影的幂次损失

研究推导，待复核。沿用[真空梯度预算](energy.md)的记号，在三维、任意固定有限 $N\ge2$、$\beta>0$ 且 $m_*(\beta)=0$ 下，取周期侧壁的正方截面，边长 $L$，$A=L^2$。记 $d=E/A$。取[单点场增压](../sampling/sparse.md)的指数 $\alpha>0$，使得 $H(t)\le C t^{1+\alpha}$ 于 $0\le t\le1$，记 $\theta=\alpha/(1+\alpha)$。可用 $\alpha=3/61$，在 $N\ge3$ 可取任意 $\alpha<7/135$。只对零场平移不变参考律 $\pi$ 用[平移不变态分类](../../input/README.md#哪些温度必须分清)。

## 一整层的投影

令 $P$ 为真实切口坐标空间 $\mathbb R^{NA}$ 上的任意确定正交投影，秩 $r$。对每个 $0<v<1$，所有 $2\le H\le L/100$ 的整数尺度，有
$$
 \boxed{\quad
    \frac1A\,\nu_v\|PC_v\|^2
      \le C(\delta^{2\theta}+\delta),\qquad
            \delta=H^{-\alpha}+Hd+r/A .
       \quad}                                                      \tag{1}
$$
不要求投影的基局域，用到的是维数。设 $0<d\ll1$，$L\ge 200d^{-1/(1+\alpha)}$。在 $r\le A d^\theta$ 时，由 (1) 得
$$
     \frac1A\,\nu_v\|PC_v\|^2\le C d^{2\theta^2} .
$$
所以这部分坐标对总荷的贡献至多为
$$
 \boxed{\quad
  \left|\int_0^1 \frac{\operatorname{Im}\mathbf E
          [\bar A_v (J P C_v)\cdot\nabla A_v]}{A Z_v}\,dv\right|
                        \le C d^{1/2+\theta^2} .
      \quad}                                                       \tag{2}
$$
只须取 $H=\lceil d^{-1/(1+\alpha)}\rceil$，对切口和自旋同时用 Cauchy 及[精确预算 (1)](energy.md#精确预算)。例如保留水平频率 $|k|\le c_N d^{\theta/2}$ 的实正交投影满足此秩界，计入全部内坐标。若 $|q|/A$ 仍比 $d^{1/2+\theta^2}$ 大任意多倍，则 $I-P$ 在同一读数中必须承担主项。该断言尚未压低高频贡献，不能据此得到三次化学势上界。

## 分离小块的联合熵

将两个周期坐标分别切成长度在 $[H,2H]$ 的区间，由此铺成互不交的矩形表。用固定种数的颜色使同色的块在三维里的外盒互不相邻。具体地，以块中某中心点在第零层为心，内盒取最大范数半径 $2H$，外盒取 $4H$，在冲突图上贪心着色即可。两个整数层 $0,1$ 的对应块都在内盒。

固定一色，取该色块的并 $D$。令 $\Pi_D$ 为各块独立的参考律，每块从 $\pi$ 取 $0,1$ 两层的边缘，再加该块独立高斯桥只读 $C_v$。则
$$
        D_{\rm KL}\big((\nu_v)_{C_v|_D}\Vert\Pi_D\big)
                      \le C A (H^{-\alpha}+Hd).                     \tag{3}
$$
取 $m=6H$，在 $\mathbf P$ 给定 $X_{-m},X_m$ 的图上再给定同色外盒以外。各外盒内是条件独立的普通零场 Gibbs 核。[任意边界密度比 (1)](../sign/layer.md)给每块的内盒对数密度比上界 $C H^{2-\alpha}$，继而在每块只读高斯桥后仍成立。所有同色块合计付 $C A H^{-\alpha}$，对给定的每份外界一致。故对切口该色坐标的任意有界实测试 $V$，由[局部观察 (3)](energy.md#对任意局部观察的限制)得
$$
    \nu_v V-\log\Pi_D e^V\le 2m E+C A H^{-\alpha}.
$$
取上确界即得 (3)。这里保留同色坐标之间所有可能的依赖。

## 任意方向的指数矩

在全切口空间中把只含该色的读数记成 $C_D$，其余位置补零。对任意实单位向量 $u$ 以及 $t\ge0$，
$$
    \log\Pi_D\exp(t u\cdot C_D)
             \le C A^{(1-\alpha)/2} t^{1+\alpha}+ C t^2 .
                                                                    \tag{4}
$$
确实，[任意向量场表 (7)](../anisotropy/range.md#增压与一个行列式)传到 $\pi$ 后，给出每份场表的对数矩上界 $\sum_i H(|h_i|)$，且 $H(s)\le s$ 使实场幂界可延到 $s>1$。把场沿两层分成系数 $1-v,v$ 后对各点用 Hölder 就得到首项，独立桥给第二项。

对投影像的单位球面取基数至多 $5^r$ 的 $1/2$ 网。由 (4) 及单方向 Chernoff，
$$
     \Pi_D\{\|P C_D\|>\sqrt A\,s\}
         \le 5^r\exp[-c A\min(s^{1/\theta},s^2)]\qquad(s>0).
$$
具体可取 $t=c_0\sqrt A\min(s^{1/\alpha},s)$，$c_0$ 充分小。零秩时结论直接成立。令 $W=\|P C_D\|/\sqrt A$、$\ell(s)=\min(s^{1/\theta},s^2)$。尾积分给 $\log\Pi_D e^{c A\ell(W)/2}\le C(1+r)$，与 (3) 合用得到 $\nu_v\ell(W)\le C\delta$。先作有界截断后单调收敛即可。由 $s^2\le\ell(s)^{2\theta}+\ell(s)$ 和 Jensen，$\nu_v W^2\le C(\delta^{2\theta}+\delta)$。最后按固定种数的颜色相加，用 $\|\sum w_j\|^2\le(\#j)\sum\|w_j\|^2$ 即得 (1)。
