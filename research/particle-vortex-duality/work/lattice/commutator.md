# 时间零磁通的能量双交换子

**研究推导，待复核。** 使用[带荷短时脉冲的强极限](pulse.md#结论)和[连续磁通板](sector.md)。各扇区用相同的单位电荷 $e$，$c_e=e/(2\pi)$，物理时间生成元为 $H$。所有交换子先按能量二次型解释。

## 确切的能量变化

设 $\mathcal D=\operatorname{Dom}H^{1/2}$，
$\mathcal E[u,v]=(H^{1/2}u,H^{1/2}v)$，内积在第二变量线性。$W(f)=e^{iQ(f)}$，$f\in H^1(\mathbb R^2;\mathbb R)$。则 $W(f)$ 保持 $\mathcal D$，存在关于 $f$ 实线性的 Hermitian 型 $B(f)$，使
$$
 \boxed{\quad
    W(f)^* H W(f)=H+B(f)+\tfrac12 c_e^2\|\nabla f\|_2^2 I .
       \quad}                                                      \tag{1}
$$
对任意 $u\in\mathcal D$，
$$
        |B(f)[u,u]|\le \sqrt2 c_e\|\nabla f\|_2
                                 \mathcal E[u,u]^{1/2}\|u\| .
                                                                    \tag{2}
$$
共轭一次还有
$$
        W(f)^* B(g) W(f)=B(g)+c_e^2(\nabla f,\nabla g) I .          \tag{3}
$$
因而作为 Weyl 群的混合二阶型导数，
$$
                 [Q(f),[H,Q(g)]]=c_e^2(\nabla f,\nabla g)I .
                                                                    \tag{4}
$$
这些公式仅定义了所说的型及其导数，并未假设两个无界等时算符可在任意 $\mathcal D$ 向量上连乘。

**推导。** 由[板的闭性 (10)](sector.md#同列完备化)，
$$
       W(sf)^*e^{-tH}W(sf)=K_t(s\mathbf1_{(0,t)}(\nabla f,0)).
$$
取 $v(\tau,x)=(\nabla f(x),0)$ 于单位时间窗。右侧是 $K_t(s\sqrt t\,v_t)$。取 $s, -s$ 两式相加，按[板的范数导数估计](sector.md#原格的板范数)除去零阶和二阶后，余项为 $O_{s,f}(t^2)$。由[脉冲公式 (1)](pulse.md#结论)的二阶导数，
$$
  \operatorname*{s-lim}_{t\downarrow0}
     \frac{2e^{-tH}-W(sf)^*e^{-tH}W(sf)-W(-sf)^*e^{-tH}W(-sf)}{t}
                =s^2 c_e^2\|\nabla f\|_2^2 I .                    \tag{5}
$$
原来的 $O(1)$ 上界已经保证 $W(sf)$ 保持 $\mathcal D$，因为两份 $1-e^{-tH}$ 都非负。取两式的差，除以 $t$，余下三阶起的贡献为 $O_{s,f}(\sqrt t)$。左右型极限存在，故一次项本身的型极限存在且实线性，这就给 (1)。对所有实 $s$ 用能量非负取判别式得 (2)。对 $W(f)W(g)=W(f+g)$ 分两次求能量改变，交叉项即为 (3)。更直接地，对 (1) 在 $f\to sf+u g$ 取 $\partial_s\partial_u$，得 (4)。

## 实时间的型和真空的能量矩

在 $u,v\in\operatorname{Dom}H$ 上，有
$$
     B(f)[u,v]= i\big((Hu,Q(f)v)-(Q(f)u,Hv)\big).
                                                                    \tag{6}
$$
由[能量型上的单片界](form.md#任意有限能量向量)，$Q(f)$ 在 $\mathcal D$ 上定义。故可先微分 $W(sf)^*e^{-tH}W(sf)$，再用 $(1-e^{-tH})/t$ 在 $\operatorname{Dom}H$ 上的强极限。上面的奇次余项估计保证这给的正是 (1) 的一次系数。若按[真实闭性 (4)](sector.md#原格的板范数)读取，(6) 亦是开板内的空间磁通对 $\nabla f$ 的平均再乘 $-i$，取宽度趋零的型极限。

在原真空 $\Omega$ 上 $\mathcal E[\Omega,\Omega]=0$，故
$$
   \mathcal E[W(f)\Omega,W(f)\Omega]
        =\mathcal E[Q(f)\Omega,Q(f)\Omega]
        =\tfrac12 c_e^2\|\nabla f\|_2^2 .                          \tag{7}
$$
第二个等号所需的域和数值可直接从 (5) 得到。把式 (5) 的二阶导数作用在真空的两端，左侧是
$2t^{-1}(Q(f)\Omega,(1-e^{-tH})Q(f)\Omega)$ 对应的系数，首项一致为 $c_e^2\|\nabla f\|_2^2$。同一个结果也由相邻片差的真空二阶矩
$E(Q_t(f)-Q_0(f))^2$ 除以 $t$ 得到。单调极限给 (7)，无需预设等时电场存在。

## 无穷远荷在能量范数中的收敛

采用[有隙真空给出的对数截断](infinity.md#结论)。对任意 $u\in\mathcal D$，每个固定 $s$，
$$
           W_b(s f_j)u\longrightarrow e^{isb}u
                                        \quad\text{于 }\mathcal D .
$$
由 (1)–(2)，能量范数趋于原值；Hilbert 范数中已有强收敛，故在图空间中先有同一弱极限，再由范数收敛得强收敛。相同证明对任意收敛的 $s_j$ 适用，所以收敛在紧段一致。这个加强并未把 $Q_b(f_j)$ 本身的强导数极限推广到所有有限能量向量。
