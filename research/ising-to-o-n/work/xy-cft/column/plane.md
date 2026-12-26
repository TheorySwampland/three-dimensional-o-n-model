# 一层磁窗的各阶实际范数

**原格条件推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)。全格自由零场点积在轴距 $s$ 记作 $a_s^2$，$h_s=1/(s^3a_s)$。本页假定齐次磁化满足
$$
                     M(h_s)\le C a_s\qquad(s\ge1).                \tag{1}
$$
$K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h$ 是全格齐次纵场的横向核。设 $f$ 为[标准无限长自由柱](../../lee/spectrum.md)一层上的概率表，$\max f_i\le C_0/R^2$。真空单层律记作 $\pi$，$Z_f=\sum_i f_i e^{\mathrm i\theta_i}$。

## 面场与矩

* 对全格或任意削弱子图，在一个坐标格面上放纵场 $0\le u_i\le C_1/(s^2a_s)$，其余处无场，则
$$
               \boxed{\qquad \sup_x m_x(u)\le C' a_s .\qquad}       \tag{2}
$$
* 对任意 $1\le p\le R^2$ 的整数，令 $r_p=\lfloor R/\sqrt p\rfloor$。有
$$
             \boxed{\quad
      c a_{r_p}\le \|Z_f\|_{L^{2p}(\pi)}\le C a_{r_p} .
                      \quad}                                        \tag{3}
$$
上界只需 (1) 于尺度 $s=r_p$。下界允许 $f$ 任意，且不需 (1)。

## 正场核的一层行和

先证 $h>0$ 时
$$
      \sum_{y\in\mathbb Z^2}K_h(t,y)
           \le C\big[s^2 a_s^2+\chi_h/s\big],\qquad
               \chi_h=M(h)/h,\quad t\in\mathbb Z .                  \tag{4}
$$
按[正场逐点比较](../../lee/response.md)有 $0\le K_h(x)\le G_0(x)/2$，其中 $G_0$ 是全格零场点积。还有
$$
      K_h(x)\le k_h(|x|_\infty),\qquad
      K_h(x)\ge k_h(|x|_1),\qquad k_h(d)=K_h(de_1)
$$
且 $k_h$ 不增。说明后者如何保留纵场。对[两种反射](../../infrared/scale.md#自由态与两个方向的反射)，在镜点对用 $a_x\pm b_x$，固定面上取 $b_x=0$。同侧 $u,v$ 在面外时，反射前后的横向二点差为
$$
                    2\langle\cos a_u\cos a_v\sin b_u\sin b_v\rangle .
$$
这用到同时取反全部 $b$ 的对称性。新增场的成对权是 $e^{2h\cos a_x\cos b_x}$，面上权为 $e^{h\cos a_x}$。把它们和普通成对边都作幂展开。每项的 $a$ 积分由非负 Fourier 系数给出非负，$b$ 积分在各点把邻接余弦拆成同色内积，按单点奇次消去也非负。跨越半格面的自镜像边保留 $e^{\beta\cos 2b_x}$ 的单点权，仍关于正弦和余弦各自变号不变。故同侧比较成立。由自由穷竭、压缩坐标和合并坐标得上述两侧界。

由全格 Ward 求和 $\sum_x K_h(x)=\chi_h$，在 $|x|_1\le d$ 内用下界即有 $k_h(d)\lesssim \chi_h/(d+1)^3$。因此 (4) 左侧对 $|y|_\infty>s$ 的部分至多为 $C\chi_h/s$。内侧按零场轴值求和，用 $2\Delta<2$ 和[正规变化](../pole/harmonic.md)，至多为 $C s^2a_s^2$。这证得 (4)。

把场 $u$ 补强到全格上的 $h_s+u$。由[纵向截断不超过横核、横核随场下降](../../lee/response.md)，
$$
       m_x(u)\le M(h_s)+\sum_y K_{h_s}(x-y)u_y .
$$
有限支撑场时先补到大有限自由盒再取极限。任意面场以有限支撑单调逼近。由 (1)，$\chi_{h_s}\lesssim s^3a_s^2$，故 (4) 给 (2)。

## 单层真空上的估计

下界就是[整层同号范数](norm.md#结论)取 $F=Z_f^p$。上界取 $s=r_p$，$t=p/a_s$。在柱中放面场 $tf$，每点至多 $C_0/(s^2a_s)$，故
$$
          \log\mathbb E_\pi e^{t\Re Z_f}\le C t a_s\le C p .
$$
按旋转不变性，指数展开只有各半正负腿的项，保留第 $2p$ 阶即得
$$
                 \frac{(t/2)^{2p}}{(p!)^2}\mathbb E_\pi |Z_f|^{2p}
                                 \le e^{C p} .
$$
取根得上界。

## 两个矩阶的严格分离

记 $D_k=\|Z_f\|_{L^k(\pi)}$，$k>0$ 可为实数。存在固定 $c>0,k_0$，一致于 $k_0\le k\le R^2$，有
$$
                  D_k^k\le e^{-ck}D_{2k}^k .                         \tag{5}
$$
事实上先用 (3) 及邻近偶数得到 $D_k\asymp a_{r_{\lfloor k\rfloor}}$，取固定充分大的 $L$，由 $\Delta>0$ 和正规变化可令 $D_{k/L}\le D_k/2$。这里取 $k_0$ 充分大。由 Hölder，$H(v)=\log\mathbb E_\pi |Z_f|^v$ 凸，故
$$
        H(2k)\ge H(k)+\frac{H(k)-H(k/L)}{1-1/L}
                 \ge 2H(k)+\frac{k\log 2}{L-1} .
$$
这就得到 (5)。若只需某一个 $k$，上界只在 $k/L$ 附近的偶数阶使用。
