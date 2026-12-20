# 二次谐波的四点检验

以下 $N\ge2$ 为固定整数，模型是任意有限图上的零场自由单位球面铁磁。采用[两窗口径向比较](../dimer-hit/amplification.md)，令 $S=\sum_i u_i s_i,\ T=\sum_i v_i s_i$，其中 $u,v\ge0$。记 $m=\langle S\cdot T\rangle$。

## 判据

选定一个复二次齐次调和多项式 $Z$，要求在某个同时转动若干正交平面的单参数群下有荷二。用先验归一到 $\int |Z|^2=1$。总可取 $(s^1+\mathrm i s^2)^2$ 的正倍数。写
$$
  Z_a=Z(s_a),\qquad G_{ab}=\langle Z_a\bar Z_b\rangle
       =\left\langle \frac{N(s_a\cdot s_b)^2-1}{N-1}\right\rangle .
$$
后一等式由整体正交平均，故 $0\le G_{ab}\le\langle s_a\cdot s_b\rangle^2$，见[二次谐波界](../dimer-hit/cubic/angle.md)。

考虑四个互异点 $a,b,c,d$。若对所有这样的图都满足
$$
  \boxed{\quad
  \operatorname{Re}\langle Z_a Z_c(\bar Z_b+\bar Z_d)^2\rangle
                 \le 2(G_{ab}+G_{ad})(G_{cb}+G_{cd}),
  \quad}                                                             \tag{1}
$$
则任意图上有
$$
   \boxed{\qquad
     \big|\operatorname{Cov}(|S|^2,|T|^2)\big|
                  \le\frac{2}{N}\, m^2 .
   \qquad}                                                           \tag{2}
$$
其实只需检验下述带两个简单端块的重复图。即使容许 (1) 右侧再加
$$
              C_N\left(\max_{x\in\{a,b\},\,y\in\{c,d\}}
                                          \langle s_x\cdot s_y\rangle\right)^{2-o(1)},
$$
结论仍成立，其中 $o(1)$ 在单元复制次数趋于无穷时取零。这里没有对这些重复图证明 (1)。

若二次荷源 $\langle\exp\sum(p_iZ_i+q_i\bar Z_i)\rangle$ 在代入 $(\mathrm i p,\mathrm i q)$ 后有实稳定逼近，则会给出 (1)。确实固定 $q_b=q_d=1$，其余 $q$ 置零，在 $p=0$ 测 $p_a,p_c$ 的 Rayleigh 不等式，用总荷守恒。对比[一次谐波](../continuity/cut.md)，(1) 将传递阶数由一升到二，恰好与标量传递同阶。

## 两个端块

若 (2) 失败，由[正侧放大](../dimer-hit/amplification.md)，可取另一有限图单元及窗口，使
$$
        c=\operatorname{Cov}(|S|^2,|T|^2)>2m^2/N,\qquad m>0.
$$
以下固定这一个单元，零场概率记为 $\mu$。取 $l$ 个独立单元，并加相互作用
$$
 \epsilon (s_a+s_b)\cdot S_1
 +\epsilon\sum_{j=1}^{l-1} T_j\cdot S_{j+1}
 +\epsilon T_l\cdot (s_c+s_d).
$$
两端的二点块单独取作用 $J_*s_a\cdot s_b$ 和 $J_*s_c\cdot s_d$，共同的端块零场律写为 $\mu_*$。总图的期望以下标 $l$ 标出。

把 $Z_a\bar Z_b$ 在端块独立作整体转动的平均，得到 $H=P_2(s_a\cdot s_b)$，$P_2(x)=(Nx^2-1)/(N-1)$。用 $U=s_a+s_b$，则
$$
            \operatorname{Cov}_{\mu_*}(H,|U|^2)>0.                    \tag{3}
$$
因为在 $J_*=0$ 时协方差为零，对 $J_*$ 的导数是 $2\mathbb E_0[P_2(x)x^2]>0$。先固定充分小的 $J_*>0$，下面 $\epsilon>0$ 足够小且不随 $l$ 改变。

## 传递

在 $L^2(\mu)$ 上取核 $K(x,y)=\exp(\epsilon T(x)\cdot S(y))$，积分右变量。与所引放大相同，整体正交不变的子空间上有单首值与单次值
$$
     \lambda_0=1+O(\epsilon^2),\qquad
     \lambda_1=\epsilon^2 c/(2N)+O(\epsilon^4),
$$
余谱半径为 $o(\epsilon^2)$。奇空间的谱半径为 $\epsilon m/N+o(\epsilon)$。记 $H'=P_2(s_c\cdot s_d)$，按所引证明把两端的一阶真键换为 $H,H'$，可得
$$
   \operatorname{Cov}_l(H,H')\sim C_\epsilon
                (\lambda_1/\lambda_0)^{l-1},\qquad C_\epsilon>0 .       \tag{4}
$$
为说明正系数，用 $H-\mu_*H$ 积掉左端后所得函数为
$\epsilon^2\operatorname{Cov}_{\mu_*}(H,|U|^2)|S|^2/(2N)+O(\epsilon^4)$，
右端把 $S$ 换成 $T$。次投影的极限为
$(|T|^2-\mu|T|^2)\otimes(|S|^2-\mu|S|^2)/c$，所以 (3) 保证两端扣除首投影后，次项首系数严格正。

还需控制偶函数中整体转动平均为零的部分。投影到该子空间，核按算子范数展开为
$$
       \frac{\epsilon^2}2 \sum_{\gamma=1}^{d}
                  \langle B_\gamma,T(x)T(x)^{\mathsf T}\rangle
                  \langle B_\gamma,S(y)S(y)^{\mathsf T}\rangle
                                 +O(\epsilon^4),
$$
其中 $B_\gamma$ 为无迹实对称矩阵的正交规范基，$d=(N-1)(N+2)/2$，内积为 Frobenius 内积。前项的全部可能非零本征值相同，值为 $\epsilon^2 h$，其中
$$
     h=\frac{\mu[(S\cdot T)^2-|S|^2|T|^2/N]}{(N-1)(N+2)} .
$$
两组基函数的交叉 Gram 矩阵为标量阵，由共同转动对称。这也可直接将四阶张量按三种两两收缩展开，再用基的零迹得到。

有 $0\le h\le m^2/N^2$。为证，取 $k$ 个单元串成一条链，并接两枚独立新自旋 $e,f$，首尾分别接至 $S_1,T_k$。所有相邻单元间及单元与新自旋之间用相同的 $z$ 连接。则
$$
   \langle e\cdot f\rangle_z
       =\frac{z^{k+1}}{N}\left(\frac{m}{N}\right)^k
                             +O_k(z^{k+3}),\qquad
   \langle P_2(e\cdot f)\rangle_z
       =\frac{z^{2k+2}}{N(N+2)} h^k+O_k(z^{2k+4}).
$$
在每条连接上分别至少取一次或二次才有非零传递。二次时只保留上面的无迹对称基，端点的单位自旋给首系数 $1/(N(N+2))$，每个内部单元多给 $h$。首系数也可由 $k=0$ 时直接展开 $\exp(z e\cdot f)$ 得到。应用二次谐波界，先送 $z\downarrow0$，再将 $k$ 次根送到极限即得所需范围。

因此对充分小固定的 $\epsilon$，可选 $0<p<1$ 使奇空间谱半径除以 $\lambda_0$ 小于 $p$，而零转动平均偶空间的谱半径除以 $\lambda_0$ 小于 $p^2<\lambda_1/\lambda_0$。用谱半径公式控制各次幂，所有真自旋的跨端二点都为 $O_\epsilon(p^l)$。两侧为偶函数、至少一侧的转动平均为零时，跨端期望均为 $O_\epsilon(p^{2l})$。这是因为各端积分和传递都与转动可交换。

在 (1) 左侧，$Z_a Z_c\bar Z_b^2$ 和 $Z_a Z_c\bar Z_d^2$ 至少一端转动平均为零。交叉项只剩 $2\langle H H'\rangle_l$ 加 $O_\epsilon(p^{2l})$。右侧同样只剩 $2\langle H\rangle_l\langle H'\rangle_l$ 加该误差。由 (4) 即得矛盾，也包含所许的额外误差。

## 二次多项式的选择

若取 $Z$ 正比于 $(s^1+\mathrm i s^2)^2$，其单点 $\mathbb E|Z|^4=6N(N+2)/[(N+4)(N+6)]$。在 $N\ge5$ 时大于二，单点已经排除前述实稳定性，也排除所有图的无误差 (1)，只要把四点用强边锁到一起即可。因此需要换多项式或只处理指定端块。

对 $N=2k$ 可以取
$$
         Z=\sqrt{(k+1)/2}
                \sum_{\ell=1}^k(s^{2\ell-1}+\mathrm i s^{2\ell})^2 .
$$
去掉常数后，它在单点恰为 $S^k$ 上均匀向量的前两个坐标组成的复数。事实上转动使其相位均匀，实部为 $2B-1$，$B$ 服从 $\mathrm{Beta}(k/2,k/2)$，这给出该球面的一维边缘，由平面旋转不变性定出分布。从而 $\mathbb E |Z|^4=2(k+1)/(k+3)<2$。奇数 $N=2k+1$ 时可仍取前 $2k$ 坐标的这一个和，再归一化。此时单点四阶矩等于
$$
 \frac{2(k+1)}{k+3}
   \cdot\frac{\mathbb E B_*^4}{(\mathbb E B_*^2)^2},
                  \qquad B_*\sim{\rm Beta}(k,1/2).
$$
这个单点计算不自动传递到多点图。
