# 零场下任意矩阵键的一阶响应

研究推导，待复核。三维最近邻铁磁球面，$N\ge3$，固定正紧逆温区间。令 $s=S(\beta)<\infty$ 是[温度比较](thermal.md)中的单分量零场磁化率，$L=\log(2+s)$。先取该温度下充分大的偶环面，写 $G_{ij}=\langle X_i X_j\rangle$，即本文的 $G$ 只取单分量。各无向边任取一个方向，允许 $e=(k,k)$ 表示单点。

给任意实源表 $b=(b_j)_{j\in\Lambda}$ 和三个分量标号 $a,c,d$，取输出轴 $r$。记
$$
  U_i=\sum_{e=(k,l)}
       \left|\sum_j b_j
          \operatorname{Cov}(s_i^r s_j^a,s_k^c s_l^d)\right| .
$$
则
$$
 \boxed{\qquad
     \|U\|_2\le C s^{23/8}L^{1/4}\|b\|_2 .
       \qquad}                                                      \tag{1}
$$
范数均用点计数测度。将所有输入、输出分量合并只要扩大常数。因此在每条边的作用里加 $t s_k^{\mathsf T}A_e s_l$，$\sup_e\|A_e\|_{\rm op}\le1$，单点项也允许，则原点处整张二点矩阵的一阶导数在 $\ell^2$ 上的算子范数有同一上界。这里没有要求 $A_e$ 正定、同向、平移不变，甚至求和前保留了每条边的绝对值。

在零场偶周期局部极限上，(1) 先对有限支撑 $b$ 和有限批边由逐项收敛得到，再扩大边集，由完备性延拓。该结论直接控制无限图的协方差和。本文不对破坏铁磁性的扰动断言有一致的实参数区间。

## 一个半正定二次型

写 $z=X+\mathrm iY$，$Z(p,q)$ 是加入 $p\cdot z+q\cdot\bar z$ 后的有限配分。记
$$
 \begin{aligned}
   D_{ik}[b]&=-\partial_{p_i}\partial_{p_k}\log Z(0,b/2)\\
      &=(Gb)_i(Gb)_k-
                \tfrac18\sum_{j,l} b_j b_l
                              \langle z_i z_k\bar z_j\bar z_l\rangle,\\
   H[b]&=\sum_{i,k}D_{ik}[b].
 \end{aligned}                                                      \tag{2}
$$
第二行由总荷平衡。对每一对固定的 $i,k$，$D_{ik}[b]$ 是 $b$ 的半正定二次型。事实上按[混合源比较 (2)](probe.md#混合二阶导数的平方根)的证明，在齐次实稳定逼近上置 $q_j=1/y_j$，用 Rayleigh 不等式及三阶界。实基点不要求 $y_j$ 为正，先让每个 $b_j$ 非零。原配分在 $p=0$ 与 $q$ 无关而严格正，故取极限后得到所述非负性，再用连续性。写 $B_{kl}=\partial_{p_k}\partial_{q_l}\log Z$，同一个证明给
$$
   B_{kl}(0,b/2)=2G_{kl},\qquad
   |\partial_{p_i} B_{kl}(0,b/2)|
                      \le 4\sqrt{G_{il} G_{kl} D_{ik}[b]}.           \tag{3}
$$
等式仍由总荷平衡。此时的三阶读数关于 $b$ 正好是线性的。

还可把 (2) 看成共同实场 $h b$ 下
$\langle Y_iY_k\rangle-\operatorname{Cov}(X_i,X_k)$ 的 $h^2$ 系数。先在有限体积作 Taylor 展开，同号两次源微分后须余下两枚异号腿，最低次即为 (2)。

## 行和在任意频率的控制

有
$$
                  H[b]\le C s^{19/4} L^{1/2}\|b\|_2^2.              \tag{4}
$$
先取 $1\le b_i\le2$。把一元配分沿 $h b$ 的对数导数记成 $B(h)$，令 $d_b(h)=B(h)/h-B'(h)$。由 Lee–Yang 及偶整函数的一阶增长，虚轴正半轴上的零点写成 $\mathrm i t_j$，计重数，有
$$
      d_b(h)/h^2=4\sum_j(t_j^2+h^2)^{-2},\qquad
            d_{b,*}:=\lim_{h\downarrow0} d_b(h)/h^2
                     =\sum_{i,k} b_i b_k D_{ik}[b] .
$$
右端的系数等式用了齐次旋转给出的
$B(h)/h=\sum_{i,k}b_i b_k\langle Y_iY_k\rangle_{h b}$。由[逐点复场无零区 (11)](thermal.md#有限周期配分的一段无零区)，可以取
$$
                  t_j\ge v=c s^{-31/16}L^{-5/8}.
$$
故 $d_{b,*}\le4d_b(v)/v^2$。由[有限图平均微分式 (2)](average.md#有限图的微分式)，将场系数除以二并把场强乘二，且各点磁化
$m_i(v)\le v(Gb)_i\le C v s$，得
$$
      H[b]\le d_{b,*}
         \le C|\Lambda|s^{16/5} v^{-4/5}
         \le C|\Lambda|s^{19/4}L^{1/2}.
$$
各点磁化上界用[同号二阶的非负性 (3)](probe.md#混合二阶导数的平方根)沿射线积分，并用原图周期磁化率收敛。首个不等式用了 $b_i\ge1$。

对实表 $|b_i|\le1$，将 $b$ 写成 $2[(3+b)/2-3/2]$，由半正定性得到同一上界乘常数。最后 $H$ 的矩阵平移不变，平面波是本征向量。每个模一的平面波分实虚两部用上一界，范数平方恰是 $|\Lambda|$。逐频率除以体积即得 (4)。

## 从混合荷读出普通键

记 $P_{ij|kl}$ 为零场四腿展开中 $ij,kl$ 分别互接的质量，按不同颜色指定两对外腿，故
$$
  \langle s_i^r s_j^a s_k^c s_l^d\rangle
     =\delta_{ra}\delta_{cd}P_{ij|kl}
       +\delta_{rc}\delta_{ad}P_{ik|jl}
       +\delta_{rd}\delta_{ac}P_{il|jk}.
$$
三个质量都非负，重合点仍按标签计算。记 $L_{ij;kl}=P_{ij|kl}-G_{ij}G_{kl}$。在 (2) 取 $b=e_k+e_l$，只留四点矩中两枚负荷分别占 $k,l$ 的贡献，得
$$
       P_{ik|jl}+P_{il|jk}\le (G_{ik}+G_{il})(G_{jk}+G_{jl}).
                                                                    \tag{5}
$$
重合点也可把两个 $e_k$ 作有区别的标签。由 (3) 及四腿的收缩，
$$
 \begin{aligned}
   \tfrac12\partial_{p_i}B_{kl}(0,b/2)
       &=\sum_j b_j
          \big(L_{ij;kl}+P_{il|jk}-G_{il}G_{jk}\big),\\
   \left|\sum_j b_j L_{ij;kl}\right|
       &\le 2\sqrt{G_{il}G_{kl}D_{ik}[b]}
            +C(G_{ik}+G_{il})[(G|b|)_k+(G|b|)_l].
 \end{aligned}                                                      \tag{6}
$$
其中 $G|b|$ 是矩阵乘法。(5) 也把协方差中其余配对的贡献归入 (6) 末项。这个末项对边求和后取 $\ell^2$ 范数，至多 $C s^2\|b\|_2$，因为邻接矩阵的范数有界，$G$ 的范数至多 $Cs$。首项用 $G_{kl}\le1$，对每个 $i$ 按边做 Cauchy，
$$
   \sum_i\left(\sum_{e=(k,l)}
                       \sqrt{G_{il} G_{kl}D_{ik}[b]}\right)^2
         \le C s \sum_{i,k}D_{ik}[b]
         \le C s^{23/4}L^{1/2}\|b\|_2^2 .
$$
这就得到 (1)。

若只取 $b=\mathbf1$，(4) 可直接用[同号导数的零点值 (7)](thermal.md#比通常平方根和稍长的实场区间)在有限图上的同样证明。沿齐次温度方向，(6) 解释了为什么得到的幂次正是同号四阶幂次先加一再除以二。
