# 同一份样本上整圈方向的双重冲突

**研究推导，待复核。** 在[单周期或连通集异常的条件角图](neutral.md#环带和穿出簇号的全分量版本)取选中的环带 $P$ 及核心 $U$，令 $S$ 是正中完整截层。$\lambda_u$ 是给定平面外投影后全格的自由角律，$\rho_u$ 是同一投影下 $P$ 的自由角律。设 $d=d(R)\ge a n$。本页可先给定整份实际自旋和两套逐边均匀数，然后按全部这些数据选择角方向。还允许从一族低能的事先给定的空间转动中挑一张。

## 同时比较

在 $U$ 中每条内边给两枚相互独立的均匀数 $V_{e,1},V_{e,2}$，所有数与自旋独立。对平面角 $\phi$，把 $X,Y$ 的两根轴同时转过 $\phi$，在这组轴上用同一套均匀数作通常的两色开边。即在第一色用
$$
        p_{e,1}(\phi)=1-\exp\{-2\beta (X_i^\phi X_j^\phi)_+\},
                   \qquad e=ij
$$
与 $V_{e,1}$ 比较，第二色同理。每个角度均按[穿出簇标号](label.md#只有穿出的簇需要读号)及[单色、两色代价](quadrant.md#必须同时给定两套号)计算
$$
                 k,\qquad L_\rho,\qquad A_\lambda,B_\lambda,
                      \qquad \ell_\lambda .
$$
$k$ 为两色触及 $S$ 和 $U$ 内边界的簇数之和。配分比均按当前角度的无号记录和两套实际号计算，第一色或第二色改成全正时只改需要读的簇号。下标省略给定的 $u$。另记
$$
          R_S=\log\frac{d(\rho_u)_S}{d(\lambda_u)_S}(s_S).
$$
它对共同转角不变。

取任意有限族 $\mathcal F$ 的确定性实角表 $f$，定义在 $P$ 中，在 $S$ 上分别是常数。再将每点自旋先转过 $f_i$ 才按上述 $\phi$ 开边。费用
$$
       b=\log|\mathcal F|+
           \beta\max_{f\in\mathcal F}
                       \sum_{i\sim j,\ i,j\in P}(f_i-f_j)^2 .
$$
特别可只取 $f=0$。有绝对常数 $C$，在上述几何下，
$$
 \boxed{\begin{aligned}
  \mathbb E_\eta\sup_{f\in\mathcal F,\phi}
       \big[(\log 2) k +L_\rho+A_\lambda+B_\lambda+
                             (R_S-\ell_\lambda)_+\big]
                &\le C(d/M+b)+o_M(n),\\
  \mathbb E_\eta\inf_{f\in\mathcal F,\phi}\ell_\lambda
                &\ge d-C(d/M+b)-o_M(n).
 \end{aligned}}                                                     \tag{1}
$$
这里 $M$ 是固定的分带数，所有转动表可共用两组均匀数。若转动表在 $U$ 的两侧边界分别为常数，可在两侧各作常数延拓，此时费用只计 $U$ 中的边。

## 单个方向的指数矩

先固定 $u$。用 $W$ 记全部振幅和内部开闭，$z$ 为需要的簇号。所有配分比都按自然的条件积分定义。记 $K(u)\ge0$ 为下文用到的有限个齐向端点曲率上界之和乘足够大的固定常数。按[条件环境](tilted-rod.md#冻结后计数)，$\eta(K(u))=o_M(n)$。由[不同穿出簇数](crossing.md#在选中环带上的数目)，
$$
       \mathbb E_{\rho_u} 2^{k/2}\le e^{K(u)} .
$$
给定 $W$ 后，实际号的概率 $q(z)$ 至多为全正概率，且 $e^{L_\rho}\le1/q(z)$。因此
$$
             \mathbb E_{\rho_u} e^{L_\rho/2}
                       \le\mathbb E_{\rho_u}\sum_z\sqrt{q(z)}
                       \le e^{K(u)}.                               \tag{2}
$$
由[一组簇号取正的比较](label.md#只有穿出的簇需要读号)，
$$
 A_\lambda+B_\lambda\le L_\rho+K(u),\qquad
      \frac{p_\lambda(W,z)}{p_\rho(W,z)}
                \ge \exp\{-K(u)-L_\lambda\}.
$$
给定 $W,z$ 后 $S$ 上的自旋服从两份相同的条件律。故在最后一式的两边同时添入 $S$ 的自旋，用 $e^{R_S}$ 作测试，得到
$$
                   \mathbb E_{\rho_u} e^{R_S-L_\lambda}
                                      \le e^{K(u)} .               \tag{3}
$$
这是只控制 $U$ 内一组号后的读数，不要求这些号确定 $U$ 的全部自旋。

为转到所有方向，只需对三个非负量
$$
        Z=(\log 2) k,\qquad L_\rho,\qquad (R_S-L_\lambda)_+
$$
分别估计。对固定角度和 $f=0$，由以上各式
$\mathbb E_{\rho_u} e^{Z/2}\le 2e^{K(u)}$。

## 不丢失切换瞬间

固定一份自旋。每边每色的开率关于方向是分段光滑函数，均匀数落在严格正图形上的交点给出开闭切换。每项至多有固定个切换，除零概率情形外不同项不同时切换，不会只在一个孤立角度接触均匀数。在切换之间，所读簇号不变，因为每个这类簇都包含开边，端点分量不可能经过零。所有振幅随角度 Lipschitz，常数至多一。

当开闭及所读号固定，$L_\rho,L_\lambda$ 的角 Lipschitz 常数至多 $C_\beta |U|$。事实上 $W$ 在 $U$ 内的先验和开闭因子对全部相容号相同，在配分比中消去。只须对接到 $U$ 外的边看振幅变化，外部自由积分及未知内部号的求和均保留同一对数界。后者不要求外图的体积有界。由此在网格 $|U|^{-1}$ 阶的确定方向网以外，只需再检查每一切换的两侧极限，最大值至多另加固定常数。把未触开边的零分量按极限定义即可。

例如某边某色的开率记作 $p(\phi)$。在该项的切换角上求和，先对自己的均匀数积分，在每个单调段作换元。若这一项强制为开或关时的 $Z$ 记作 $Z_1,Z_0$，只需对两种 $l=1,0$ 分别控制
$$
       \int_0^{2\pi}\mathbb E_{\rho_u}
          \left[\mathbf1_{\{p>0\}} |p'(\phi)|e^{Z_l/6}\right]d\phi .
$$
设 $p_1=p,p_0=1-p$。在固定 $\phi$，对另外的均匀数及自旋用 Hölder，上式的被积函数至多为
$$
       \big(\mathbb E_{\rho_u}[p_l e^{Z_l/2}]\big)^{1/3}
       \left(\mathbb E_{\rho_u}
            \mathbf1_{\{p>0\}} |p'|^{3/2}p_l^{-1/2}\right)^{2/3}.
$$
第一项内的期望至多是原来的 $\mathbb E_{\rho_u}e^{Z/2}$。第二项对关边用 $1-p\ge e^{-2\beta}$。对开边，$p$ 在正区与 $r_i r_j|\cos(\theta_i-\phi)\cos(\theta_j-\phi)|$ 在常数倍内，$|p'|\le C_\beta r_i r_j$。两点角的密度对独立先验有统一上界，负半次方可积，费用不含半径的倒数。第二色同理。相加得
$$
          \mathbb E_{\rho_u}\exp\left(\tfrac16\sup_\phi Z\right)
                        \le C_\beta(1+|U|) e^{K(u)} .               \tag{4}
$$
这一换元不要求每个开边本身都有统一正概率。

## 从自由角图换回实际样本

在固定投影的 $P$ 上，用[有限转动二阶矩](turn.md#允许轴在空间中缓变)，把角表 $f$ 作用到自由样本，密度比的二次矩至多为 $\exp(\beta\sum_{i\sim j}(f_i-f_j)^2)$。仍用同一套均匀数。用 Cauchy 和 (4)，再对 $f$ 求和，
$$
       \log \mathbb E_{\rho_u}
        \exp\left(\tfrac1{12}\sup_{f,\phi} Z\right)
                       \le K(u)+b+C_\beta\log(2+|U|).
$$
里面的测试实际只读 $U$ 的角和均匀数。故换到 $\eta$ 只需[核心相对熵](neutral.md#环带和穿出簇号的全分量版本)，得到
$$
         \mathbb E_\eta\sup_{f,\phi} Z
                   \le 12(9d/M+b)+o_M(n),
$$
其中 $R\le n$ 保证对数点数是 $o(n)$。因为 $f$ 在 $S$ 上为常数，$R_S$ 取值始终不变。再用 $L_\lambda=A_\lambda+B_\lambda+\ell_\lambda$，三项上界合成 (1) 第一行。最后，
$$
            \mathbb E_\eta R_S
              =\int\big[D((\eta_u)_S\Vert(\lambda_u)_S)
                        -D((\eta_u)_S\Vert(\rho_u)_S)\big]d\eta(u)
                       \ge (1-9/M)d ,
$$
即得第二行。

(1) 的下界针对样本内的下确界再取平均。没有证明每个样本的 $R_S$ 都达到 $d$ 阶，也没有从方向的连续变化推出一定有某一角度的冲突代价小。
