# 任意三维测试的长方形环量下界

**条件定理，研究推导待复核。** 采用[任意方向上界](vector.md)的全格真空连续流 $X$、$G=\mathcal G_X$ 和 $P_L$。记
$$
       P_-(F)=\liminf_{L\to\infty} P_L(F),\quad
       P_+(F)=\limsup_{L\to\infty} P_L(F),\qquad
                    H(F)=\int_{\mathbb R^3}G(|F|).
$$
先在任一正交标架和任一原点下写坐标 $(x,y,z)$。固定 $\lambda\ge0$，取水平长方周
$$
      \gamma(r,z)=
          \partial([-\lambda-r,\lambda+r]\times[-r,r])\times\{z\},
                     \qquad p(r)=4(\lambda+2r).
$$
固定绕向，记单位切向量为 $\tau$。给 $0<a<b$ 和有界区间 $J$，令 $U$ 是上述 $(r,z)\in(a,b)\times J$ 的周的并。这里 $r=\max(|x|-\lambda,|y|)$，忽略四处转角，体积元就是 $dr\,dz$ 乘以弧长元。给向量测试 $F$，
$$
             \mathcal C F(r,z)=p(r)^{-1}\oint_{\gamma(r,z)} F\cdot dx .
$$
有
$$
    \boxed{\quad
             P_-(F)\ge \int_{(a,b)\times J}
                            p(r)\,G(\mathcal C F(r,z))\,dr\,dz .
             \quad}                                                  \tag{1}
$$
可以在右侧加和任意有限个两两互离的这种区域，各自的原点、长边轴、$\lambda$、$a,b,J$ 和绕向可不同，坐标轴须来自同一正交标架，允许排列和变号。对任意光滑紧支 $F$ 成立。若使用原格 $X_R$，各轴直接取格轴，沿 $R,L\to\infty$ 的任意次序有相同下界，右边用当前的 $G_R=\mathcal G_R$ 后加 $o(1)$。这是在一般向量窗中抽取一部分环量，不要求窗支在管内。

## 两种坐标单位

先在原格上证明。写 $F_L=F(\cdot/L)$，则 $X_R(F_L)=L X_{LR}(F)$。固定 $0<\eta<1/10,\ 0<\rho<1$ 与大整数 $K$。记
$$
       k=\lceil K R\rceil,\qquad
       W_0=8k+1,\qquad w=4\lceil k/(1-\eta)\rceil,\qquad
       d=\lceil 2(1+\eta)w\rceil .
$$
把几何原点和 $\lambda$ 按 $LR$ 倍取到最近整数。令 $r,z$ 分别按格坐标选取，间距 $d/(LR)$，且离参数矩形边界至少 $3w/(LR)$。对应管的格点半边长为 $D_2=LRr$、$D_1=D_2+\lfloor LR\lambda\rceil$，高度 $LRz$，半宽 $w$，其余见[长方环管](rectangle.md#两种直段的组合)。对固定的几何及大 $L$，所有短半边均至少 $64w$，各管互离。多区域可先在参数矩形缩小任意固定量，留出外部间隙，最后撤去这一缩小。

在每只管上用[闭一形式校准](cubic.md#从三维窗减去每个管的闭一形式)，以周长 $p_i=4(D_1+D_2)/(LR)$ 的格点取整周的环量 $\Phi_i$ 为精确系数。于是只含这些自由管的并图上有
$$
                 X_R(F_L)=L\sum_i\Phi_i W_i+L X_{LR}(B).
$$
$W_i$ 为第 $i$ 只管的绕数。按[互离延拓](recover.md#消去各管内的余测试)，将每管的余窗在距中央周最大坐标距离 $(1+\eta/2)w/(LR)$ 处截断。固定 $1/2<\alpha<1$ 时，$B$ 支在固定盒内，且 $\|B\|_{C^{0,\alpha}}\le C_{F,K,\eta}L^{\alpha-1}$。因此剂量 $-\rho L/(1-\rho)$ 下余窗的对数矩为 $O(1+L^{3\alpha})$，一致于 $R\ge1$。

## 逐管优化荷密度

由[全部荷的长方管概率 (2)](recover.md#反射帽可占任意固定比例的横宽)，在剂量 $\rho L$ 下第 $i$ 管的主项对数矩至少为
$$
   \sup_{q\in\mathbb Z}\{\rho L\Phi_i q-(LR p_i+Cw) E_q(k)\}-C_\eta
     =\frac{L W_0^2}{R^2}
                p'_i\,\mathcal G_{R,k}(\rho\Phi_i/p'_i)-C_\eta ,
                   \qquad p'_i=p_i+Cw/(LR).
$$
这里 $\mathcal G_{R,k}$ 为自由横宽的压强，$\Phi_i$ 与取整前的环量相差 $O_F(1/(LR))$。除以 $L^3$ 再求和，格点面积元为 $(d/(LR))^2$，常数费用只占 $O_{K,\eta}(L^{-1})$。由于 $p_i$ 有固定正下界，压强在紧区间一致 Lipschitz，所得下界是
$$
       (W_0/d)^2 \int_{(a,b)\times J}
                    p(r)\,\mathcal G_{R,k}\big(\rho\mathcal C F(r,z)\big)
                         \,dr\,dz -o_L(1).
$$
如[整体恢复的 Hölder 步](recover.md#消去各管内的余测试)，把余项移走，再将测试按原值补回全格，只会使对数矩下界增加或损失 $o(L^3)$。由[横宽一致逼近](width.md)，可依次送 $L\to\infty$、$K\to\infty$、$\rho\uparrow1,\eta\downarrow0$，误差一致于 $R$。这给原格断言。固定 $L$ 先送格距的方向只需要指数矩的一致可积性，故可传到 $X$。在连续极限使用一次整体旋转，即得 (1)。

## 将取等问题放到三次可积窗

$P_-,P_+$ 都唯一连续延伸到 $L^3(\mathbb R^3;\mathbb R^3)$，且满足
$$
          0\le P_-\le P_+\le H,\qquad
          |P_\pm(F)-P_\pm(B)|
             \le C(\|F\|_3+\|B\|_3)^2\|F-B\|_3 .                    \tag{2}
$$
这里延伸的是大尺度增压的上下极限，没有假设 $X$ 本身能作用在所有 $L^3$ 测试上。确实先在光滑紧支窗上比较，设 $M=\|F\|_3+\|B\|_3$、$\delta=\|F-B\|_3/M$，可设 $\delta>0$。将 $F$ 写成 $(1-\delta)B+\delta[B+(F-B)/\delta]$，用每个 $P_L$ 的凸性，再用[各向同性上界](vector.md)及 $G(s)\le C|s|^3$ 估计最后一项。分别取上、下极限，再交换两表即可。$H$ 同样连续。由弧长平均的 Jensen 和体积元公式，(1) 也连续延伸到这一空间。

给上述互离区域，在各自的参数域取实 $u(r,z)$，满足 $\int p |u|^3<\infty$，定义
$$
              F_0(x,y,z)=u(r,z)\tau(x,y,z)
$$
并在所有区域外取零。由 (1) 和 (2)，
$$
          \boxed{\quad P_-(F_0)=P_+(F_0)=H(F_0)
                                 =\sum\int p G(u).\quad}             \tag{3}
$$
这是对带直角转弯的紧支环流的精确取等，按先平滑、后取大尺度上下极限、最后撤去平滑解释。加上任意紧支光滑梯度不改变两个 $P_\pm$。对于一般 $F$，(1) 也可直接判别长波增压严格为正。例如 $\mu=\sup\{s\ge0:G(s)=0\}$ 有限，若存在一张上述周有 $|\mathcal C F|>\mu$，则 $P_-(F)>0$，因为附近一片参数都严格超出零区。这里没有把所有闭曲线的优化替换成长方形的优化。
