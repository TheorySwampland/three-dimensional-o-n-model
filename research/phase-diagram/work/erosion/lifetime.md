# 标记压强的温度微分与整条链的修正

研究推导，待复核。沿用[单枚标记](mark.md)。在有限铁磁 XY 图上给各点总时间 $r_i>0$，取各处标记参数均为 $z$。记未按体积除的亏损
$$
                D_z(r)=z\sum_i r_i-\log(F_z(r)/Z(r)).
$$
取[普通开迹](../inequality/erase.md#完整路与擦圈) $W^r_{ab}$，质量 $\sqrt{r_ar_b}G^r_{ab}$。沿链用实际时间，记各点总时间为 $\tau_i$，$T=\sum_i\tau_i$。写
$$
       \Delta_z(\tau)=D_z(r)-D_z(r-\tau),\qquad
             \psi(t)=1-(1+t)e^{-t}.
$$
下文给出把标记亏损用于闭迹损耗时，一项修正必须承担的总量。即使只观察带根闭迹，不对温度积分，该项也不能一致地小。

## 有限图公式

对 $a\ne b$，$J_{ab}$ 是单条无向键的强度。则
$$
 \boxed{\quad
     \partial_{J_{ab}} D_z(r)
        =\int dW^r_{ab}\left[1-(1+zT)e^{-zT+\Delta_z(\tau)}\right].
 \quad}                                                             \tag{1}
$$
$a=b$ 时右边恒为零。

事实上按[生成式 (1)](mark.md#生成式和剩余半径)用 $M=\operatorname{diag}(t)-J/2$、$R=M^{-1}$。有
$$
    \partial_{J_{ab}}\mathcal L F_z
                =(\mathcal L F_z)\left[R_{ab}+z\sum_i R_{ai}R_{ib}\right].
$$
这里 $R_{ai}R_{ib}=-\partial_{t_i}R_{ab}$ 恰在普通开迹上乘了 $\tau_i$。故反变换再除以 $F_z(r)$ 等于对 $W^r_{ab}$ 积分，乘子为
$$
      (1+zT)\frac{F_z(r-\tau)/Z(r-\tau)}{F_z(r)/Z(r)}
                =(1+zT)e^{-zT+\Delta_z(\tau)} .
$$
从普通键导数中减去这项即得 (1)。$a=b$ 时把两种配分在 $t_a$ 上取负导数，同样反变换，除配分后两者都等于 $r_a$。

## 以总时间作权

以下用 $r=\mathbf1$，省略上标。写
$$
 \begin{aligned}
   L_{ab}&=\int_0^1 z^{-2} W_{ab}\big(\psi(zT)\big)\,dz
             =W_{ab}(T-1+e^{-T}),\\
   C_{ab}&=\int_0^1 z^{-2}
              W_{ab}\!\left((1+zT)e^{-zT}(e^{\Delta_z(\tau)}-1)\right)dz .
 \end{aligned}
$$
第一式分部积分。对固定图，$T\le |V|$，$D_z(s)=O_V(z^2)$ 一致于 $0\le s_i\le1$，由[标记恒等式 (2)](mark.md#生成式和剩余半径)用 $s_i s_j K^s_{ij}\le1$ 即知，故两项都存在。$C_{ab}$ 不先取绝对值。

取三维最近邻自由立方盒 $V$。对 $\beta_\chi\le\beta\le\beta_c$，
$$
        C_{aa}=L_{aa}=\tfrac12\sum_i K^V_{ai}+O(1).
$$
等式由 (1) 和[时间矩 (1)](mark.md#生成式和剩余半径)得到。在盒中心 $a$ 固定时，右边趋于无穷，因为二荷盒和发散。

对真实近邻键 $e$，若存在非平凡区间 $[u,v]\subset[\beta_\chi,\beta_c]$，则
$$
 \boxed{\quad
  \frac1{|V|}\int_u^v\sum_e C_e\,d\beta
     =\frac1{|V|}\int_u^v\sum_e L_e\,d\beta+O(1)
     \longrightarrow\infty .
 \quad}                                                              \tag{2}
$$
事实上两侧之差由 (1) 给出，为 $D_z(\mathbf1)/|V|$ 在两端点的差按 $dz/z^2$ 积分，利用[有限盒的亏损上界](mark.md#对角参数均匀时的亏损) $O(z^{2p-1})$，$p>1$。对不同的 $i,j$，在 $j$ 处对 $u_i^2\bar u_j^2$ 连同 Gibbs 权微分并积分，得
$$
    2K^V_{ij}=\frac\beta2\sum_{w\sim j}
             [c_V(2i-j-w)-c_V(2i-3j+w)]
        \le \frac\beta2\sum_{w\sim j} c_V(2i-j-w).
$$
这里 $u_i$ 为单位复自旋，$c_V$ 是整数荷矩，位置兼表单位荷。对 $i,j$ 求和，由 $W_{jw}(\tau_i)=c_V(2i-j-w)/2$，得到
$$
              \sum_{i\ne j} K^V_{ij}\le\beta\sum_e W_e(T).
$$
左边除体积在每个所取温度都趋于无穷，先只求和固定距离再用自由极限即可。右边用 $W_e(T)\le L_e+1$ 并对温度用 Fatou，证得 (2)。

## 一个不能成立的局部估计

在上述同址情形，不可能有某个非负函数 $\omega$，满足 $\omega(z)\to0$ 且 $\int_0^{z_0}\omega(z)\,dz/z<\infty$，并在充分大体积、全部 $0<z\le z_0$ 上
$$
                  \Delta_z(\tau)\le zT\omega(z)
                        \quad W_{aa}\text{ 几乎处处}.                 \tag{3}
$$
如存在所取非平凡温区，则 (3) 对 $W_e$ 在温区及真实近邻键上一致也不可能。确实可令 $\omega\le1/2$。则 $C$ 在小参数部分的上界为对链积分
$$
        T\int_0^{z_0} (1+zT)e^{-zT/2}\omega(z)\,\frac{dz}{z}
                  \le C T\int_0^{z_0}\omega(z)\,\frac{dz}{z}.
$$
缩小 $z_0$ 使系数至多 $1/2$。从 $z_0$ 到一，按 (1) 及非负的 $\partial_{J_e}\log F_z$，在同址或温度积分后，$C-L$ 都有一致的体积平均上界。具体地同址为零，温度积分后仍是端点亏损之差。大参数的 $L$ 也一致有界。于是与 $L$ 的发散矛盾。

同址还有定量版本。固定 $\beta_\chi\le\beta\le\beta_c$，令 $\rho=\limsup_R\log Y_R/\log R$，沿用[二荷盒和的记号](range.md#结论)。若 $\rho>0$，将 (3) 换为 $\Delta_z(\tau)\le \lambda zT$，仍要求在全部小参数和大体积上一致，则必有
$$
                    \lambda\ge \frac{2\rho}{3+\rho}.               \tag{4}
$$
否则取 $(3-\rho)/(3+\rho)<q<\min(1,1-\lambda)$。记 $b=1-\lambda$。分部积分给出
$$
    \int_0^\infty \left(1-(1+zT)e^{-b zT}\right)\frac{dz}{z^{1+q}}
      =\frac{\Gamma(1-q)}q b^{q-1}(b-q)\,T^q .
$$
从 $z_0$ 到无穷的积分至多 $z_0^{-q}/q$。由同址 (1) 及假设，小参数部分对 $W_{aa}$ 积分应非正，故 $W_{aa}(T^q)$ 一致有界。

另一方面，按[纪录求和 (3)](range.md#取可以求和的一组半径)，有趋远的纪录 $l$ 使 $B_l F_l\ge l^{\rho-o(1)}$。这里可先取达到上指数的 $R$，在 $O(\log R)$ 个项中取最大。由该页 (4) 和所引二阶矩，令 $T_l$ 为链在 $E_l$ 中的总时间，有
$$
        W_{oo}(T_l)\gtrsim B_l F_l,\qquad
        W_{oo}(T_l^2)\lesssim B_l F_l^2.
$$
两式插值得 $W_{oo}(T_l^q)\gtrsim B_l F_l^q$。右边为
$l^{-3(1-q)/2}(B_l F_l)^{(1+q)/2}$，趋于无穷。先取固定的 $l$ 读有限盒极限，便与刚才的一致上界相矛盾。

这表明不能把单点齐次图上的温度预算直接沿链每一步使用。若要按 (1) 区分单一临界温度与非平凡温带，尚需找到同址公式没有的约束。
