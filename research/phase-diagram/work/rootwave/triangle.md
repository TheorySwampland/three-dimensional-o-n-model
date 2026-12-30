# 同号三阶给体根的强三次矩

研究推导，待复核。沿用[计数谱](coin.md)的三维最近邻铁磁单位球面、$D_h=T_h-H_h$、$J_D(h)=h^2\sum |x_1|D_h(x)/2$ 及体根测度 $\sigma$。固定 $N\ge2$，取
$$
  \chi=M(h)/h,\qquad \delta=1-h M'(h)/M(h),\qquad
  E_k(h)=\int_0^\infty
          \left(\frac{h^2}{h^2+r^2}\right)^k\,d\sigma(r).
$$
有 $E_1=h M/2,\ E_2=h M\delta/4$。以下在 $0<h\le1$ 工作。

## 结论

有绝对常数 $C$ 使
$$
    \boxed{\qquad
       \frac{hM\delta^2}{8}\ \le E_3(h)
                      \le C [J_D(h)^{3/2}+(hM)^3].
        \qquad}                                                       \tag{1}
$$
左侧为 $E_2^2/E_1$。右侧在任意正紧温区至多 $C' J(h)^{3/2}$，因为 $J_D\le2J$，且 $J(h)\gtrsim h^2$ 由[最近邻下界](../pressure/seam.md#在第一矩给出的宽度内收缩)得到。这里 $C'$ 允许依赖 $N$ 与温区。(1) 保留了远离首根一端的整个三次矩，若只用[逐层切面 (2)](coin.md#结论)的 $\epsilon^{-3}$ 直接对阈值积分会有对数损失。

若 $\beta\in\mathcal D_N$，则在充分小的 $h$ 有
$$
    \boxed{\qquad
         \max\big\{\chi^{-8/3},hM\delta^2\big\}
                         \lesssim E_3(h)
                         \lesssim J_D(h)^{3/2}.
       \qquad}                                                       \tag{2}
$$
因而 $J_D(h)\gtrsim\chi^{-16/9}$，且
$$
          \int_0^1 J_D(h)^{3/2} h^{-16/11}\,\frac{dh}h=\infty .
                                                                    \tag{3}
$$
这里用的核是同场的纵横之差，未以横核替换它。所有发散点均可取，不要求 $\mathcal D_N$ 连通。

## 三条边在最大尺度上有两条相当

在周期盒的两类荷表上取 $p=q=h\mathbf1/2$，对数配分记 $F(p,q)$。由[一类荷的生成式 (3)](coin.md#有限周期上的一类荷)，以 $V$ 记体积，则
$$
      \left.\frac1{2V}\frac{d^3}{dt^3}F((1+t)p,q)\right|_{t=0}
           =\frac1V\sum_j\left(\frac{h^2}{h^2+r_j^2}\right)^3 .
$$
设 $u(x)=h\sqrt{D_{h,V}(x)}/2$。同号两阶为 $-F_{p_i p_j}=D_{h,V}(i-j)$，故[实稳定三阶式 (4)](../disorder/stable.md#实稳定多项式的两个局部界)给出
$$
             \frac1V\sum_j\left(\frac{h^2}{h^2+r_j^2}\right)^3
                   \ \le\ \sum_{x,y} u(x) u(x-y) u(y).
                                                                    \tag{4}
$$
固定 $q$ 后第一表实稳定，允许重复位置，亦见[同号源的微分](../disorder/thermal.md)。这里的常数已按正荷强度 $h/2$ 计算。

对任意非负实表 $u$，用周期最大距离 $|x|$。按 $2^j\le1+|x|<2^{j+1}$ 分片为 $u_j$，$j\ge0$，写
$$
       b_j=2^{j/2}\|u_j\|_2,\qquad W=\sum_j b_j^2 .
$$
三条边由大到小的片号为 $i\ge j\ge k$ 时必有 $i-j\le2$。用两次 $\ell^2$ 和一次 $\ell^1$，其和至多
$$
          C \|u_i\|_2\|u_j\|_2\|u_k\|_1
            \le C 2^{k-i} b_i b_j b_k ,
$$
因片上点数至多为 $C2^{3k}$。先对 $k$ 求和再对另外两个片号求和，得到
$$
        \sum_{x,y}u(x) u(x-y) u(y)
                   \le C W\,\sup_j b_j
                   \le C W^{3/2}.
                                                                    \tag{5}
$$
在 (4) 中 $W\le\sum_x(1+|x|)u(x)^2
 \lesssim J_{D,V}(h)+(hM_V)^2$，非零格距用坐标对称，原点用[同号两腿](window.md#同号两腿限制小体积) $D_{h,V}(0)\le M_V^2$。固定正场传到体极限，左侧用体根的变换或其导数，右侧用 $D\le2T$ 的一致指数尾，得到 (1)。式 (5) 还说明若 (1) 的上界同阶达到，则在某一个二进片上已有固定比例的一次矩加对角量。

## 发散点

由[弱场下界](../disorder/average.md)有 $\chi(s)\gtrsim s^{-6/11}$，XY 也可用[更强的已知下界](../pressure/seam.md#横向质量所在的最小半径)。取 $s=c\chi(h)^{-11/6}$，$c$ 固定充分小，使 $\chi(s)\ge4\chi(h)$，故 $s<h$。由 Stieltjes 变换
$$
   \chi(s)\le 2s^{-2}\sigma([0,h])+2\chi(h)
$$
得到 $E_3(h)\ge\sigma([0,h])/8\gtrsim\chi(h)^{-8/3}$。因 $(hM)^3\chi^{8/3}=h^{1/3}M^{17/3}\to0$，(1) 右侧的对角项可吸收，得到 (2)。

又有 $\int_0^1 r^{-16/11}\,d\sigma(r)=\infty$，由同一弱场下界及[根的负矩](../response/count.md#对数尺度上的后果)。对每个 $0<r<1/2$，在 $h\in[r,2r]$ 有 $[h^2/(h^2+r^2)]^3\ge1/8$，故 $\int_0^1 E_3(h)h^{-16/11}dh/h=\infty$。应用 (2) 即得 (3)。
