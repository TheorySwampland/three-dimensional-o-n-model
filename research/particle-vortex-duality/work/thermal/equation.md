# 升温磁律确定体压强和零场磁化率

**条件推导，待复核。** 采用[升温压强](bulk.md)同一列，$z_R=v_R^{-1}$，每个方向减去 $t/T_R$，$t\ge0$。记
$$
          \Psi_t(H)=\mathfrak P(t,H)-\mathfrak P(t,0),
            \qquad \phi_t=\Phi^{-3t}
$$
为同一磁单位下的体磁压强与整空间磁场。令 $\nu_t$ 为其第一分量的二点位移测度，故 $\mathbb E\phi_t^1(f)^2=\int(f*\check f)\,d\nu_t$。第一分量比点积小一半。使用磁场在有界区域上的矩界定义格胞指标的测试，等价于光滑逼近。

## 结论

取 $B_m=[0,m)^3$，$m$ 沿正整数趋于无穷。则
$$
 \boxed{\qquad
       \Psi_t(H)=\lim_{m\to\infty}\frac1{m^3}
                  \log\mathbb E e^{H\phi_t^1(\mathbf1_{B_m})},
       \qquad
       \lim_{H\to0}\frac{2\Psi_t(H)}{H^2}
                       =\nu_t(\mathbb R^3)\in(0,\infty] .
       \qquad}                                                      \tag{1}
$$
第一极限在实参数紧集上一致。它先在同一格距列取固定物理体积，再令体积趋于无穷，所得与[先取热力学极限 (1)](bulk.md#结论和减除)相同。第二式读的是极限场，不要求原格磁化率在缩放下无逃逸。

## 留下间隙的平铺

设 $P_{R,t}(H)=R^3[P_\infty(b_R(t),h_R(H))-P_\infty(b_R(t),0)]$，$F_{m,R}=(R^3v_R)^{-1}\sum_{x\in R B_m}s_x^1$。由同向磁场 Ginibre，
$$
             m^{-3}\log\mathbb E_{b_R(t)}e^{H F_{m,R}}
                                  \le P_{R,t}(H).                  \tag{2}
$$
只需 $H\ge0$。固定整数 $k\ge1$，在每个边长 $nR=(m+k)R$ 的格胞中只给一个边长 $mR$ 的子胞加场 $h_R(H)$。记该周期场的增压乘 $R^3$ 为 $P^{\rm gap}_{R,t}(H)$。按格点平移平均，场的强度变为 $\theta h_R(H)$，$\theta=(m/n)^3$。压强关于实场凸，故
$$
       P_{R,t}(\theta H)\le P^{\rm gap}_{R,t}(H)
        \le n^{-3}\big[\log\mathbb E_{b_R(t)}e^{H F_{m,R}}
                                      +C_{m/k}\big] .              \tag{3}
$$
为说明上界，在全格均匀 $b_R(t)$ 上一次添加一份子胞的正场。此前已加场与该子胞至少相隔 $kR$。两者的混合压强由[正交比较](../../../ising-to-o-n/work/lee/phase/angle.md#定理)至多为相应两组相对角曲率的 $2\log2$ 倍。把当前子胞分成 $O((1+m/k)^3)$ 个直径至多 $kR/100$ 的块，每块将外端增至远壳，并补边至临界，得 $C_{m/k}\le C(1+m/k)^3$。这个常数不依赖前面已有的子胞数、$R$、$H$ 或 $t$。在大自由盒中同样成立，裸子胞读数先用全格上界，除以体积送热力学极限即得。周期压强的存在可沿整胞切盒，切口损失除以体积趋零。

固定 $m,k$，(2)–(3) 取格距极限，由[真实全格生成函数](background.md)及 (1) 号[体压强结论](bulk.md#结论和减除)，
$$
     \Psi_t(\theta H)-n^{-3}C_{m/k}
               \le m^{-3}\log\mathbb E e^{H\phi_t^1(\mathbf1_{B_m})}
               \le\Psi_t(H).
$$
磁指标的逼近可用有界窗 Wick 及边缘薄带的二阶矩界，在任意固定 $m$ 上一致。取 $k=\lceil m^{3/4}\rceil$，由实凸性和紧集上一致界，误差为 $O(m^{-1/4})$。这就证明第一式。

## 从小场读出零频

若 $\nu_t(\mathbb R^3)<\infty$，由[实单色 Wick 上界](../../../ising-to-o-n/work/os/cluster.md#分量不等式)，每个 $m$ 都有
$$
         \log\mathbb E e^{H\phi_t^1(\mathbf1_{B_m})}
                  \le \tfrac12 H^2\int|\kern1pt B_m\cap(B_m+x)\kern1pt|
                                             \,d\nu_t(x) .
$$
该式在格点先对正窗使用，指数矩传递后取极限。右边至多 $\tfrac12H^2m^3\nu_t(\mathbb R^3)$。反向先固定 $m$，由 (2) 的极限在零点展开，得
$$
       \liminf_{H\to0}\frac{2\Psi_t(H)}{H^2}
               \ge\int\prod_{i=1}^3(1-|x_i|/m)_+\,d\nu_t(x).
$$
令 $m\to\infty$ 用单调收敛，包括总质量无穷的情形。由[升温两点保正](hot.md#同一原列的结论)，$\nu_t$ 非零。得 (1) 第二式。

因此任一 $H\ne0$ 上 $\Psi_t(H)<\Psi_0(H)$ 都证明热磁场律有别。更具体地，若有一列 $H_j\to0$ 使 $\Psi_t(H_j)=O(H_j^2)$，则热位移测度有限。由[临界磁压强下幂](bulk.md#同向磁场)，$\nu_0$ 的总质量无穷。热、临界二点必然不同，且按[热差的解析传播](../mass/turn.md#分离非零与严格损失)在任意非负非零连续紧支位移窗有严格差。位移测度有限自身没有给出指数衰减。
