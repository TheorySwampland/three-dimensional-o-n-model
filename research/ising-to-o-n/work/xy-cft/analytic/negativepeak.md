# 实际一端的正差必来自细层上概率比超过固定负幂的部分

**研究推导，待复核。** 采用[驻定一端的单侧上盖](positivepeak.md)，允许任意非磁三次正底。这里的正差按 $q_j-p$。同一幅度参数 $d\downarrow0$，$a\ge4$，$1<\rho<\infty$。本页保留一份具体的非负余项。

## 把另一个方向的差交给一个高阈值

取上页 $y=1/(100a),x=y/4,k,h,R,\Lambda$，置
$$
          D_-=\left\{\log\frac{q_{j-k,\Lambda}}{p_\Lambda}
                                      >\frac{\mathscr L}{20}\right\}.
$$
下标 $q_{j-k,\Lambda}$ 表格位集 $\Lambda$ 上的实际边缘。对 $B_{\lfloor d^{-x}\rfloor}$ 的任一子表及其任意共同私有处理，取其上的一个 $[0,1]$ 测试 $F$。则有
$$
 \boxed{\quad
       q_j(F)\le (1+d^{1/10})p(F)
                      +q_{j-k}(F\mathbf1_{D_-})+d^M.
       \quad}                                                      \tag{1}
$$
右边的 $F$ 按同一通道向粗 $k$ 步读取。任一给定正幂 $M$ 只影响所需的固定窗口、参数邻域和门槛。特别若 $p(F)\le d^\theta q_j(F)$，$\theta>0$，则
$$
       q_{j-k}(F\mathbf1_{D_-^c})\le
                             2d^\theta q_j(F)+d^M .                 \tag{2}
$$
这是对原来一份实际联合样本的限制。

证明时写 $q=q_{j-k}$，用[同表试验](positivepeak.md#外圈与同表试验)的 $O,B_z$。在试验中改从 $q$ 抽无撇表、从共同质量归一抽有撇表，仍只在无撇表上检查 $O^c$ 和地方 $B_z^c$。有撇表整盒在两律上均受四倍支配，无撇表在各所用小盒受 $2p$ 支配。交换符号后得到
$$
       \left(1-p_\Lambda/q_\Lambda\right)_+
                \le C d^{1/3}+\mathbf1_O+
                        \sum_{z\in I}\mathbf1_{B_z}+\mathbf1_{N_q},
                     \qquad q(N_q)\le d^{2M+3}.
$$
在 $D_-^c$ 的系数满足 $q_\Lambda\le d^{-1/20}p_\Lambda$。因此
$$
 \begin{aligned}
       (q_j-p)(F)
       &\le q(F\mathbf1_{D_-})+d^{2M+3}\\
       &\quad+d^{-1/20}
            \left(Cd^{1/3}p(F)+p(F\mathbf1_O)+
                                 \sum_{z\in I}p(F\mathbf1_{B_z})\right).
 \end{aligned}
$$
括号中的上盖按[驻定端的内外分离](positivepeak.md#正向差只付驻定端的罕见概率)为 $C d^{1/5}p(F)+d^{2M+2}$。取 $d$ 充分小即证 (1)。本式允许把 $D_-$ 换成
$$
            D_-\cap\left(O\cup\bigcup_{z\in I} B_z\right) ,
$$
在余项之外多付 $C d^{1/3}q_j(F)$，移到左侧后在 (1) 中给 $\mathbf1_{D_-}$ 的系数改成 $1+C' d^{1/3}$ 即可。

## 在所有粗化深度同时保留

保持同一 $x,y,R$，可取全部
$$
        \mathcal K=\left\{k\in\mathbb N:
                 d^{-y/3}\le b^k\le d^{-2y/3}\right\}.
$$
因为 $m\ll b^k$ 且 $b^k d^{-x}\ll R$ 都保留同一个严格幂隙，(1) 对各 $k$ 的常数共同，$D_-(k)$ 定义同上。可以从最细的 $q_{j-\max\mathcal K}$ 生成全部记录。因此若 $\Gamma$ 为某个 $F=\mathbf1_\Gamma$ 且 $p(\Gamma)\le d^\theta q_j(\Gamma)$，则
$$
 q\left(\Gamma\cap\bigcap_{k\in\mathcal K} D_-(k)\right)
       \ge (1-C\mathscr L d^\theta)q_j(\Gamma)-d^M .               \tag{3}
$$
此处 $q$ 表整段联合律。任一有限或对数长名单的预定公共处理只需取并。若允许额外的 $O(\mathscr L d^{1/3})$ 相对损失，上式对每个 $k$ 还同时保留上一节末尾的外圈或坏点条件。没有将不同深度的概率直接相乘。

## 最高混合矩的非负余项

为明确在[略低矩估计](../extended/fraction.md#结论)以外尚须检验的量，先取 $1<\rho\le2$。令 $r\le C\mathscr L$ 且 $A=B_r$，$g=(q_{j,A}-p_A)/(q_{j,A}+p_A)$，$\mu=(q_{j,A}+p_A)/2$。记
$$
               \nu_-(E)=q_{j-k}(\mathbf1_E\mathbf1_{D_-}),
                   \qquad E\in\sigma(A).
$$
有固定 $c>0$ 及
$$
    \boxed{\qquad
           \|g\|_{\rho,\mu}^\rho
               \le C (1+r)^{3\rho}e^{\eta\rho|j|}
                           |\Delta x_0|^\rho
                         + C d^{\rho+c}
                         +C\nu_-\{g>d^{1/40}\}.
           \qquad}                                                \tag{4}
$$
$\eta>0$ 可先取任意小固定数。该式的右端保留的是**两重**阈值事件。只给出前端 $D_-$ 的一次上盖通常不足够。

确实按[局部的响应和余项 (4)](../extended/fraction.md#不在局部盒逐原子比较)取 $Y$，有
$$
        \|Y\|_{\rho,\mu}\le C(1+r)^3 e^{\eta|j|}|\Delta x_0|,
                  \qquad E_\mu|g-Y|\le C(1+r)^C d^\gamma ,
$$
其中 $1<\gamma<\rho$ 可预先指定到满足 $\gamma+(\rho-1)/40>\rho$。在 $|g|\le d^{1/40}$ 上用
$$
                    |g|^\rho\le C_\rho |Y|^\rho+
                                C_\rho d^{(\rho-1)/40}|g-Y|.
$$
分 $|Y|\ge|g|/2$ 和另一部分即可。低于 $-d^{1/40}$ 时，用[单侧 (1)](positivepeak.md#正向差只付驻定端的罕见概率)，因该处可取 $2\tau=1/10$，其首行在负尾上直接应用。对 $G=\{g>d^{1/40}\}$ 则由 $|g|^\rho\le g$ 和 (1) 得
$$
           2 E_\mu [\mathbf1_G |g|^\rho]
                      \le 2 E_\mu[\mathbf1_G g]
                      \le d^{1/10}p_A(G)+\nu_-(G)+d^M .
$$
第一项以 $p_A(G)\le d^{-1/40}E_\mu[\mathbf1_G g]$ 吸收。留足 $\gamma$ 的余量吸收 $\mathscr L$ 的幂，即得 (4)。

若 $\rho>2$，用[整盒的有限阶展开](../extended/model.md#结论)替代上段的一次式。在 $A$ 上选 $Y$ 为除常数项以外各次项的密度乘 $p_A/(p_A+q_{j,A})$，$N>\rho$ 固定。按[移动基点的归一化](../extended/homolog.md#归一到固定柱)，每个固定次数、每个预定有限矩只付半宽的固定多项式。一次项保留 $(1+r)^3$，其余各次至少有 $|y_j|^2$，而 $|y_j|\le C d^{19/20}$，并有 $|y_j|\le C e^{\eta |j|}|\Delta x_0|+ C d^{\rho-\epsilon}$。因此在上述对数盒仍有 (4)，只需将 $d^{\rho+c}$ 的 $c$ 及输入折扣取充分小。这里 $N>\rho$ 后进一步缩小折扣使 $(N+1)19/20>\rho$，或者一开始选 $N>2\rho$。
